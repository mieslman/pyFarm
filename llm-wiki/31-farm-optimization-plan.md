---
title: Farm-Setup Bewertung & Quest-Optimierungsplan (Server 21)
author: System
date: 2026-11-29
type: plan
description: Datenbasierte Bewertung des aktuellen Farmsetups (Level 61, K4 Q92, K5 Q71, K6 Q79) mit konkreten Umbau-, Produktions- und Zukauf-Empfehlungen zur schnellstmöglichen Quest-Erfüllung.
tags: [plan, optimization, quests, farms, strategy, analysis]
---
# Farm-Setup Bewertung & Quest-Optimierungsplan

> [!NOTE]
> Datenbasis: Live-Account-Snapshot (`s21.myfreefarm.de`, Stand 2026-11-29) abgeglichen mit den offiziellen Stammdaten aus [help/26-help-buildings.md](help/26-help-buildings.md), [help/27-help-products.md](help/27-help-products.md) und [help/28-help-main-quests.md](help/28-help-main-quests.md).

---

## 1. Ist-Stand des Accounts

- **Spielerlevel:** 61 (*Freilandfürst*, ~12,42 Mrd. Punkte)
- **Vermögen:** **3.951.675 kT** | **458 Coins** | **Premium aktiv**
- **Hauptquestreihen:**
  - Kampagne 1, 2 & 3: **Abgeschlossen**
  - **Kampagne 4 (Naturschutz / Alpen / Farm 6):** Quest **92 / 99** *(noch 8 Quests)*
  - **Kampagne 5 (Wasserschutz / Wasser / Farm 8):** Quest **71 / 100** *(noch 30 Quests)*
  - **Kampagne 6 (Gourmetküche / Gewürze / Farm 10):** Quest **79 / 100** *(noch 22 Quests)*

### Aktuelle Belegung der 10 Farmen

| Farm | Slot 1 | Slot 2 | Slot 3 | Slot 4 | Slot 5 | Slot 6 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) |
| **2** | Käserei (St. 5) | Ziegenfarm (St. 5, 6) | Kuhstall (St. 5, 6) | Käserei (St. 5) | Ölpresse (St. 1) | Imkerei (St. 5, 4) |
| **3** | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) |
| **4** | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Hühnerstall (St. 4, 20) | Schafskoppel (St. 5, 6) | Biosprit-Anlage (St. 1) |
| **5** | Acker (St. 4) | Acker (St. 3) | Acker (St. 3) | Angorastall (St. 3, 3) | Wollspinnerei (St. 4) | Strickerei (St. 1) |
| **6** | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | Acker (St. 4) | *gesperrt (K4 Q99)* |
| **7** | *gesperrt* | *gesperrt* | *gesperrt* | *gesperrt* | *gesperrt* | *gesperrt* |
| **8** | Acker (St. 4) | Sushi-Bar (St. 1) | Acker (St. 4) | Acker (St. 4) | *gesperrt (K5 Q74)* | *gesperrt (K5 Q100)* |
| **9** | Marmeladenküche (St. 1) | Marmeladenküche (St. 1) | *leer (9 Mio. kT)* | *leer (19 Mio. kT)* | *leer (29 Mio. kT)* | *leer (49 Mio. kT)* |
| **10** | Acker (St. 4) | Gewürzhaus (St. 1) | Acker (St. 4) | *leer (25 Mio. kT)* | *leer (35 Mio. kT)* | *gesperrt (K6 Q100)* |

---

## 2. Engpass-Analyse (Gesamtbedarf K4 + K5 + K6 abzgl. Lager)

Berechnung unter Annahme von 20 % Gießbonus (Acker Stufe 4) und 100 % Auslastung:

| Bereich | Aktuelle Äcker | Verbleibende Acker-Stunden | Reiner Zeitbedarf | Bewertung |
| :--- | :---: | :---: | :---: | :--- |
| **Normale Pflanzen (Farm 1–4)** | **15** | **~298.874 h** | **~830 Tage** | **Flaschenhals Nr. 1 (extrem)** |
| **Bergkräuter (Farm 6)** | 5 | ~13.050 h | **~109 Tage** | Gut aufgestellt (nur noch 8 Quests) |
| **Wasserpflanzen (Farm 8)** | 3 | ~4.378 h | **~61 Tage** | Ausreichend (zzgl. 3.098 Sommerrollen) |
| **Gewürze (Farm 10)** | 2 | ~135 h | **~2,8 Tage** | Praktisch fertig (nur Sternanis-Kette) |

### Top-Defizite bei normalen Feldpflanzen (`products_v`)

| Produkt (`PID`) | Gesamtbedarf K4–K6 | Lager | Offenes Defizit | Hauptverbraucher |
| :--- | ---: | ---: | ---: | :--- |
| Klee (`3`) | 3.864.052 | 113.733 | **3.750.319** | K4 (395k), K5 (1,07 Mio.), K6 (2,40 Mio.) |
| Radieschen (`19`) | 2.838.263 | 9.537 | **2.828.726** | K6 |
| Tomaten (`21`) | 1.455.957 | 128 | **1.455.829** | K6 |
| Raps (`4`) | 1.416.697 | 500 | **1.416.197** | K6 |
| Gurken (`18`) | 1.389.343 | 4.233 | **1.385.110** | K5 |
| Zwiebeln (`22`) | 1.116.744 | 3.336 | **1.113.408** | K6 |
| Kürbisse (`38`) | 835.102 | 66.312 | **768.790** | K4 (444k), K5 (391k) |
| Erdbeeren (`20`) | 602.591 | 725 | **601.866** | K5 |
| Mais (`2`) | 599.571 | 20 | **599.551** | K5 |
| Kräuter (`6`) | 357.387 | 355 | **357.032** | K6 |
| Sonnenblumen (`7`) | 204.583 | 204 | **204.379** | K6 |
| Futterrüben (`5`) | 192.562 | 930 | **191.632** | K5 |
| Kornblumen (`8`) | 166.099 | 403 | **165.696** | K5 (43k), K6 (124k) |

---

## 3. Priorisierte Optimierungsvorschläge

### Priorität 1: 7 überflüssige Ställe & Käsereien auf Farm 2 & 4 → Äcker (Stufe 4)

Alle Tier- und Milchprodukte für die verbleibenden 60 Hauptquests sind bereits vollständig im Lager abgedeckt:

| Gebäude (Standort) | Produkt | Restbedarf K4–K6 | Aktuelles Lager | Defizit | Überschuss (verkaufbar) | Empfehlung |
| :--- | :--- | ---: | ---: | :---: | ---: | :--- |
| 2× Käserei St. 5 (F2 S1, S4) | Käse / Joghurt | 3.637 / 1.054 | 5.120 / 5.074 | **0** | +1.483 / +4.020 | **Abreißen → Acker St. 4** |
| Ziegenfarm St. 5 (F2 S2) | Ziegenmilch | 0 | – | **0** | – | **Abreißen → Acker St. 4** |
| Kuhstall St. 5 (F2 S3) | Milch | 16.053 | 28.812 | **0** | +12.759 | **Abreißen → Acker St. 4** |
| Imkerei St. 5 (F2 S6) | Honig | 2.329 | 17.347 | **0** | +15.018 | **Abreißen → Acker St. 4** |
| Hühnerstall St. 4 (F4 S4) | Eier | 14.416 | 56.939 | **0** | +42.523 | **Abreißen → Acker St. 4** |
| Schafskoppel St. 5 (F4 S5) | Wolle | 3.048 | 35.250 | **0** | +32.202 | **Abreißen → Acker St. 4** |

- **Zeitersparnis:** Normale Äcker steigen von **15 auf 22 (+47 % Kapazität)** → verbleibende Ackerzeit sinkt von **~830 auf ~566 Tage (-264 Tage)**.
- **Umbaukosten:** `291.800 kT` pro Acker bis Stufe 4 → **~2,04 Mio. kT** für alle 7 Plätze (aus den 3,95 Mio. kT sofort finanzierbar).
- **Unbedingt behalten:** **Biosprit-Anlage** (F4 S6, Logistik für Farm 5/6/8/10) und **Ölpresse** (F2 S5).

> [!TIP]
> **Hinweis zu Spezialtieren / Supertieren:** Event-Supertiere (Superhuhn, Superkuh, Superschaf, Superziege, Superbiene) gehen beim Abriss **nicht** verloren. Sie bleiben im Account gespeichert und können bei einem späteren Neubau wieder aktiviert werden. Lediglich normale Tiere, Ausbaustufen und laufende Produktionen entfallen.

---

### Priorität 2: Laufende Fehlproduktionen sofort umstellen (0 Umbaukosten)

1. **Ölpresse (Farm 2, Slot 5, Stufe 1):**
   - *Aktuell:* Produziert **Kürbisöl (`PID 119`)** — Lager: 9.771, Bedarf: 3.543 (**Defizit: 0**).
   - *Neu:* Sofort umstellen auf **Rapsöl (`PID 118`, Defizit: 7.276)**, danach kurz **Maisöl (`PID 116`, Defizit: 63)**.
   - *Ausbau:* Stufe 1 → Stufe 4 (`623.400 kT`, +15 % Tempo) oder Stufe 5 (`+796.300 kT`, +20 % Tempo) bzw. temporär eine 2. Ölpresse auf Farm 2 betreiben.
   - *Chiliöl (`PID 123`, Defizit: 875 für K5):* Benötigt die Spezialölmanufaktur → günstiger und schneller **direkt am Markt zukaufen**.
2. **Strickerei (Farm 5, Slot 6, Stufe 1):**
   - *Aktuell:* Produziert **Wollschal (`PID 156`, Bedarf: 0)**.
   - *Neu:* Sofort umstellen auf **Wollmütze (`PID 157`, Defizit: 1.475 für K4)**.
   - *Danach:* Angorawolle (9.707 / 2.018), Angorawollknäuel (6.900 / 1.962) und Wollknäuel (4.910 / 3.829) sind alle bereits übergedeckt. Sobald die 1.475 Wollmützen fertig sind, ist Farm 5 für alle Hauptquests erledigt.
3. **Handwerkerdorf (`settlers`, Quest 11):**
   - Fordert aktuell **320.923 Radieschen + 121.937 Raps** — exakt die beiden größten Engpass-Pflanzen aus Kampagne 6.
   - *Empfehlung:* Solange Hauptquests Priorität haben, **keine Radieschen/Raps ins Handwerkerdorf einzahlen**.

---

### Priorität 3: Spezialfarmen gezielt steuern

- **Farm 6 (Alpen):** Mit 5 Äckern (Stufe 4) optimal für die letzten 8 Quests (K4 Q92–99). Slot 6 wird erst mit Q99 frei.
- **Farm 8 (Wasser / Sushi-Bar):**
  - 3 Äcker (Stufe 4) genügen für die ~61 Tage Restbedarf bei Wasserpflanzen (Wasserpfeffer `PID 954`, Taro-Wurzel `PID 953`, Wassernuss `PID 956`).
  - **Slot 5 (ab K5 Q74, 19 Mio. kT) nicht freiräumen** — das Geld bringt im Pflanzen-Zukauf weit mehr Zeitersparnis.
  - **Sushi-Bar:** Rechtzeitig **3.098 Sommerrollen (`PID 970`, Lager: 0)** vorproduzieren.
- **Farm 10 (Gewürze):**
  - Nur noch **Sternanis** (`653` roh, `245` getrocknet, `236` gemahlen) offen (~2,8 Tage Ackerzeit). Alle anderen Gewürze sind im Lager bereits übergedeckt.
  - **Slots 4 & 5 (25 Mio. / 35 Mio. kT) nicht freikaufen.**
- **Farm 7 & Farm 9:**
  - Farm 7 ist durch Bauernmarkt-Level gesperrt → kurzfristig kein Hebel.
  - Farm 9 (2× Marmeladenküche) liefert keine Hauptquest-Waren, aber gute kT/Punkte zur Finanzierung von Pflanzenzukäufen.

---

### Priorität 4: Anbau- vs. Zukauf-Strategie

- **Selbst anbauen (auf den 22 Äckern):** Langzeit- und Hochpreis-Pflanzen (**Kürbisse, Kirschen, Walnüsse, Birnen, Oliven, Mirabellen, Äpfel, Pflaumen, Knoblauch, Löwenzahn, Kohlrabi, Rhabarber**).
- **Überschüsse verkaufen & Massenpflanzen zukaufen:**
  - Lagerüberschüsse (u. a. ~42,5k Eier, ~32,2k Wolle, ~15k Honig, ~12,7k Milch, ~6,2k Kürbisöl, ~4k Joghurt, Marmeladen) zu kT machen.
  - Mit den kT gezielt Kurzzeit-Massenpflanzen (**Klee, Radieschen, Gurken, Raps, Tomaten**) beim Saatguthändler bzw. am Markt zukaufen.

---

## 4. Umsetzungs-Checkliste

- [ ] **Ölpresse (F2 S5):** Produktion von Kürbisöl auf **Rapsöl** umstellen (und auf Stufe 4/5 ausbauen)
- [ ] **Strickerei (F5 S6):** Produktion von Wollschal auf **Wollmütze** umstellen (1.475 Stück für K4)
- [ ] **Handwerkerdorf (Q11):** Einzahlung von Radieschen/Raps pausieren
- [ ] **Farm 2 (S1, S4):** Beide Käsereien abreißen → **2× Acker Stufe 4** bauen
- [ ] **Farm 2 (S2, S3, S6) & Farm 4 (S4, S5):** Ziegenfarm, Kuhstall, Imkerei, Hühnerstall, Schafskoppel schrittweise durch **5× Acker Stufe 4** ersetzen
- [ ] **Chiliöl (875 Stück für K5):** Am Markt zukaufen
- [ ] **Farm 8 (Sushi-Bar):** **3.098 Sommerrollen** vorproduzieren
- [ ] **Farm 10 (Gewürzhaus):** Sternanis anbauen, trocknen und mahlen (653 / 245 / 236)
- [ ] **Lagerüberschüsse verkaufen** und Erlös in Klee/Radieschen/Raps/Gurken reinvestieren
