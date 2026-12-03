# PLAN – IKT-Lagebild Finanzsektor (zeb, CC Compliance & Resilience)

Stand: 03.12.2026 · Status: **v1 gebaut, Pilot**

## 1. Entscheidungen

| Thema | Entscheidung |
|---|---|
| Plattform | Microsoft 365 Copilot **Agent Builder** |
| Auslöser | Tagesdigest: geplanter Prompt täglich 07:30 mit E-Mail · Wochendigest: auf Abruf („Wochendigest“, „KW nn“) |
| Ausgabe | Chat-Antwort, kein Teams-Post |
| Zielgruppe | intern, zeb-Berater |
| Umfang | kein Mengenlimit; TOP ausführlich, alles andere einzeilig; leere Tage neutral ausgewiesen |
| Abruf | kuratierte seriöse Quellen (mehrere Seiten erlaubt) + freie Websuche |
| Bewertung | Schweregrad und Konfidenz jeweils hoch/mittel/niedrig |
| Bausteine | Orchestrator-Instruktionen + **Kette aus 3 Skills**; Wissensdateien als Referenzen in den Skills |

## 2. Architektur

```
Geplanter Prompt "Tagesdigest" (07:30)
  │
  ▼  instructions.md – Orchestrator: Zeitfenster, Parameter, harte Regeln
  │
  ├─[Skill 1] ikt-quellen-abrufen      → ROHLISTE      (references/quellen.txt)
  │     Prio-1/2-Quellen öffnen oder per site:-Suche, freie Suche DE/EN, C-Treffer nachverifizieren
  │
  ├─[Skill 2] ikt-vorfaelle-bewerten   → VORFALLSLISTE (references/bewertungsraster.txt)
  │     Relevanz → Dedup → UPDATE erkennen → Klassifikation → Schweregrad (I1–I7) → Konfidenz → Einstufung
  │
  └─[Skill 3] Tag:   ikt-digest-erstellen       → TAGESDIGEST  (references/digest-vorlage.txt)
              Woche: ikt-wochendigest-erstellen  → WOCHENDIGEST (references/wochen-vorlage.txt)
        Woche: Verlauf je Vorfall · Muster und Trends · Gesamtübersicht · Für die Beratung · Weiter beobachten
```

Zwischenergebnisse haben feste Blockformate (`FUND`, `VORFALL`), damit die Übergabe zwischen den Skills stabil ist. Mit `Debug: an` werden sie sichtbar.

## 3. Plattformgrenzen (Recherche 12/2026)

| Grenze | Wert | Umsetzung |
|---|---|---|
| Instruktionen | 8.000 Zeichen | instructions.md ca. 5.200 Zeichen |
| SKILL.md | < 20.000 Zeichen; max. 8 Skills pro Agent; ZIP-Upload | 3 Skills, je ca. 3.700–4.200 Zeichen + Referenz ca. 7–11 Tsd. Zeichen |
| Skills ↔ Datei-Upload | laut Berichten nicht kombinierbar (Preview) | kein separater Upload, Referenzen im Skill |
| Skills-Status | Preview, Frontier-Programm | README Schritt 0 |
| Website-Knowledge | max. 4 URLs | nicht genutzt; Quellensteuerung über quellen.txt |

## 4. Bewertungsmodell (Kurzfassung, Details in bewertungsraster.txt)

- **Relevanz:** IKT-Bezug UND Finanzsektor (DORA Art. 2, FMI oder IKT-Drittdienstleister mit FS-Wirkung bzw. Konzentrationsdienstleister) UND EU/DE-Bezug.
- **Kategorie:** CYBER / OPERATIV / DRITTANBIETER / EXTERN / UNKLAR / LAGEHINWEIS / AUFSICHT. Ohne belegte Ursache gilt UNKLAR.
- **Schweregrad:** indikativ, angelehnt an die DORA-Klassifikationskriterien (Delegierte VO (EU) 2024/1772), Indikatoren I1–I7. Ausdrücklich keine DORA-Klassifikation.
- **Konfidenz:**
  - HOCH = Betroffener oder Behörde bestätigt, oder ≥ 2 unabhängige Redaktionen
  - MITTEL = eine Redaktion
  - NIEDRIG = nur Tracker, Störungsmelder oder Social Media → nur in BEOBACHTEN
- **Einstufung:**
  - TOP = Konfidenz ≥ MITTEL und (Schweregrad HOCH oder MITTEL mit DE-Bezug bzw. Konzentrationsflag)

## 5. Qualitätsregeln

Jede Meldung mit echtem Link und Datum · keine erfundenen URLs · keine Ursachenspekulation, nur mit Zuschreibung · Duplikate gebündelt · Paywall nur Überschrift und Link · keine Leak-Seiten-Links · Leertag neutral · Grenzen der Abdeckung im Fuß.

## 6. Tests

12 Testfälle in `tests/testfaelle.md`: 9 historisch über einen Stichtag (u. a. TARGET 27.02.2025, AWS 20.10.2025, Cloudflare 18.11.2025, Störungswelle Online-Banking DE 30.11.2026, Stromausfall Iberien 28.04.2025) und 3 konstruiert (US-Bank ohne EU-Bezug, Gerücht, Leertag). Dazu 10 Tage Live-Phase mit Abnahmekriterien.

## 7. Risiken

| Risiko | Gegenmaßnahme |
|---|---|
| Skills-Preview ändert Verhalten oder Limits | Fallback: Inhalte der SKILL.md verdichtet in die Instruktionen, Referenzen als Wissensdateien hochladen (Kette entfällt, Logik bleibt) |
| Skill-Kette wird nicht vollständig durchlaufen | Orchestrator erzwingt alle drei Schritte; mit Debug prüfen |
| Websuche findet Statusseiten oder Echtzeitdaten nicht | transparent im Fuß; UPDATE-Logik für Nachzügler |
| Erfundene oder falsche Links | Regel „keine rekonstruierten URLs“ + Live-Abnahme „0 tote Links“ |
| Kein Gedächtnis → Wiederholungen | Zeitfenster nach Veröffentlichungsdatum + UPDATE-Regel |
| Nicht-Determinismus zwischen Läufen | feste Blockformate, Suchmuster, Beispiel-Digest |

## 8. Ausbaupfad (nicht v1)

Bei Bedarf an Historie, Trendauswertung oder Kanalverteilung: Power Automate (RSS) → SharePoint-Liste als Vorfallsregister → Copilot-Studio-Agent. Quellenliste, Bewertungsraster und Digest-Vorlage lassen sich unverändert übernehmen.
