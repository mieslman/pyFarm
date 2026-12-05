"""Unit tests for Global API Circuit Breaker."""

import httpx
import pytest
import respx

from app.core.circuit_breaker import CircuitBreaker, circuit_breaker
from app.core.client import MFFGameClient
from app.core.exceptions import (
    AuthenticationError,
    CircuitBreakerOpenError,
    CycleBudgetExceededError,
    UpstreamAPIError,
)
from app.worker.scheduler import worker_scheduler


@pytest.mark.asyncio
async def test_circuit_breaker_normal_operation(fast_client: MFFGameClient):
    """Test that requests pass through and circuit breaker remains CLOSED when API works normally."""
    cb = CircuitBreaker()
    fast_client.circuit_breaker = cb
    fast_client.rid = "test_rid"

    with respx.mock:
        respx.get(url__startswith="https://s1.myfreefarm.de/ajax/farm.php").mock(
            return_value=httpx.Response(200, json={"datablock": [1]})
        )

        res = await fast_client.api_call("farm", {"mode": "test"})
        assert res == {"datablock": [1]}
        assert cb.state == "CLOSED"
        assert cb.is_open is False
        assert cb.failure_count == 0


@pytest.mark.asyncio
async def test_circuit_breaker_trips_on_failed_plaintext(fast_client: MFFGameClient):
    """Test that when upstream returns plain text 'failed', circuit breaker trips to OPEN and halts further calls."""
    cb = CircuitBreaker()
    fast_client.circuit_breaker = cb
    fast_client.rid = "test_rid"

    with respx.mock:
        mock_route = respx.get(url__startswith="https://s1.myfreefarm.de/ajax/city.php").mock(
            return_value=httpx.Response(200, text="failed")
        )

        with pytest.raises(UpstreamAPIError):
            await fast_client.api_call("city", {"mode": "marketcreateoffer"})

        assert cb.state == "OPEN"
        assert cb.is_open is True
        assert "failed" in cb.trip_reason.lower()
        assert mock_route.call_count == 1

        # Subsequent call MUST be blocked by circuit breaker before any HTTP request is made
        with pytest.raises(CircuitBreakerOpenError):
            await fast_client.api_call("farm", {"mode": "getfarms"})

        # HTTP call count must still be 1! No new request was sent to the server.
        assert mock_route.call_count == 1


@pytest.mark.asyncio
async def test_circuit_breaker_trips_on_http_429(fast_client: MFFGameClient):
    """Test that HTTP 429 Too Many Requests trips the circuit breaker immediately."""
    cb = CircuitBreaker()
    fast_client.circuit_breaker = cb
    fast_client.rid = "test_rid"

    with respx.mock:
        respx.get(url__startswith="https://s1.myfreefarm.de/ajax/farm.php").mock(
            return_value=httpx.Response(429, text="Rate limit exceeded")
        )

        with pytest.raises(UpstreamAPIError):
            await fast_client.api_call("farm", {"mode": "getfarms"})

        assert cb.state == "OPEN"
        assert cb.is_open is True
        assert "429" in cb.trip_reason


@pytest.mark.asyncio
async def test_circuit_breaker_manual_reset():
    """Test resetting the circuit breaker restores normal CLOSED operation."""
    cb = CircuitBreaker()
    cb.trip("Security block")
    assert cb.is_open is True
    assert cb.state == "OPEN"

    cb.reset()
    assert cb.is_open is False
    assert cb.state == "CLOSED"
    assert cb.trip_reason is None


@pytest.mark.asyncio
async def test_scheduler_skips_cycle_when_circuit_open():
    """Test WorkerScheduler immediately skips full cycle if global circuit breaker is active."""
    circuit_breaker.trip("Simulated ban/rate-limit")
    try:
        assert circuit_breaker.is_open is True

        res = await worker_scheduler.run_cycle()
        assert res["status"] == "skipped"
        assert res["reason"] == "circuit_breaker_open"
        assert worker_scheduler.current_state == "PAUSED_CIRCUIT_BREAKER"
    finally:
        circuit_breaker.reset()
        worker_scheduler.current_state = "IDLE"
        worker_scheduler.last_error = None


@pytest.mark.asyncio
async def test_circuit_breaker_exponential_backoff_and_login_denied(fast_client: MFFGameClient):
    """Test that repeated trips apply exponential backoff and support-lockout uses >= 1h cooldown."""
    cb = CircuitBreaker(recovery_timeout_s=900.0, max_backoff_s=21600.0)
    fast_client.circuit_breaker = cb

    # First login denial with 'Support' message -> 3600s cooldown
    with respx.mock:
        respx.post(url__startswith="https://www.myfreefarm.de/ajax/createtoken2.php").mock(
            return_value=httpx.Response(
                200,
                json=[
                    0,
                    '<br><a href="https://support.upjers.com/index.php?lang=de">Melde dich bitte beim Support.</a>',
                ],
            )
        )
        with pytest.raises(AuthenticationError):
            await fast_client.login("user", "pass")

    assert cb.state == "OPEN"
    assert cb.consecutive_trips == 1
    assert cb.current_cooldown_s == 3600.0

    # Second consecutive trip doubles to 7200s
    cb.trip("Upjers Login verweigert", cooldown_override_s=3600.0)
    assert cb.consecutive_trips == 2
    assert cb.current_cooldown_s == 7200.0

    # Third consecutive trip doubles to 14400s
    cb.trip("Upjers Login verweigert", cooldown_override_s=3600.0)
    assert cb.consecutive_trips == 3
    assert cb.current_cooldown_s == 14400.0

    # Fourth consecutive trip caps at 21600s (6h)
    cb.trip("Upjers Login verweigert", cooldown_override_s=3600.0)
    assert cb.consecutive_trips == 4
    assert cb.current_cooldown_s == 21600.0

    # Reset restores base cooldown
    cb.reset()
    assert cb.consecutive_trips == 0
    assert cb.current_cooldown_s == 900.0


@pytest.mark.asyncio
async def test_client_per_cycle_request_budget(fast_client: MFFGameClient):
    """Test that MFFGameClient enforces max_requests and raises CycleBudgetExceededError before HTTP."""
    cb = CircuitBreaker()
    fast_client.circuit_breaker = cb
    fast_client.max_requests = 3
    fast_client.rid = "test_rid"

    with respx.mock:
        mock_route = respx.get(url__startswith="https://s1.myfreefarm.de/ajax/farm.php").mock(
            return_value=httpx.Response(200, json={"datablock": [1]})
        )

        for _ in range(3):
            await fast_client.api_call("farm", {"mode": "test"})

        assert fast_client.api_call_count == 3
        assert fast_client.is_budget_exceeded is True
        assert mock_route.call_count == 3

        with pytest.raises(CycleBudgetExceededError):
            await fast_client.api_call("farm", {"mode": "test"})

        # Must NOT have sent a 4th HTTP request
        assert mock_route.call_count == 3
