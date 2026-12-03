# Backlog – nächstes Update (v1.5)

Stand: 03.12.2026 · Umsetzung nach der 10-tägigen Live-Phase, gesammelt mit den Befunden aus der Live-Tabelle.

## A. Lesbarkeit Tagesdigest (Wunsch Nutzer)

| # | Punkt | Umsetzung |
|---|---|---|
| A1 | Metadaten in eine Zeile | `CYBER · Genossenschaftsbank · FR · Schwere HOCH · Konfidenz HOCH · seit 01.12.` statt 4–5 Aufzählungspunkte |
| A2 | „So what?“ und Prüffragen raus aus dem Tagesdigest | Tagesdigest = nur Fakten. Interpretation bündelt der Wochendigest („Für die Beratung“). Optional: ein Halbsatz „Relevant für: …“ in der Metazeile |
| A3 | TOP-Meldung kompakt | Titel · Metazeile · 2–4 Sätze Sachverhalt (inkl. Ursache) · Quellen in einer Zeile. Ziel: höchstens 8 Zeilen je TOP |
| A4 | WEITERE und UPDATES wirklich einzeilig | `Titel – ein Satz – Schwere/Konfidenz – [Quelle](URL)` |
| A5 | Leere Rubriken weglassen | z. B. BEOBACHTEN ohne Einträge: Rubrik entfällt statt Platzhaltersatz |
| A6 | Kurzlage auf 2–3 Sätze | keine Aufzählung, kein Schlusssatz à la „Schwerpunkte sind …“ |
| A7 | Schwere farbig (Wunsch Nutzer) | Kreis am Zeilenanfang je Meldung: 🔴 HOCH · 🟡 MITTEL · ⚪ NIEDRIG; Rubriken-Emojis (🔴 TOP, 🟡 WEITERE, 👁️ BEOBACHTEN, 🔄 UPDATES) verbindlich in Vorlage, gilt auch für Wochendigest |

## B. Bewertungslogik (aus den Testläufen)

| # | Befund | Vorschlag | Status |
|---|---|---|---|
| B1 | UPDATE vergeben, obwohl Erstmeldung im Zeitfenster lag (Europace 03.12.) | nur, wenn in der Live-Phase mehrfach: Beispiel in Teil F ergänzen | beobachten |
| B2 | Teilausfall einer FMI (eine Xetra-Partition, Dauer unbekannt) als HOCH | Teil C: „Ausfall einer FMI“ = Gesamtsystem oder > 2 h; Teilausfall = MITTEL | beobachten |
| B3 | Konfidenz bei zwei Fachmedien uneinheitlich (Avaloq MITTEL) | Teil D: Kriterium „unabhängig“ mit Beispiel schärfen | beobachten |
| B4 | Arbeitsnachweis kommt als Fließtext statt Trefferzahl je Prio-1-Quelle | wenn weiterhin: Format aufgeben, auf eine Zeile „Quellengruppen · Suchsätze n/14 · Einschränkungen“ reduzieren | beobachten |
| B5 | Laufzeit < 20 s = abgekürzte Recherche | Warnsignal in Live-Tabelle; bei Wiederholung Debug im geplanten Prompt | beobachten |

## C. Wochendigest

| # | Punkt |
|---|---|
| C1 | Gleiche Kompaktierung wie A1/A3 für „Die wichtigsten Vorfälle“ |
| C2 | „Für die Beratung“ bleibt und ist der Ort für Interpretation (Ersatz für das gestrichene „So what?“ im Tagesdigest) |
| C3 | Sammelkategorien unter „Muster“ prüfen (v1.4.3-Regel wirksam?) |

## Regel für die Umsetzung
Lesbarkeit (A, C1) wird umgesetzt. Bewertungslogik (B) nur bei Befunden, die in der Live-Phase mindestens dreimal auftreten.
