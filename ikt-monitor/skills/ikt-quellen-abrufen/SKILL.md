---
name: ikt-quellen-abrufen
description: Schritt 1 des IKT-Lagebilds Finanzsektor. Ruft öffentliche Meldungen zu IKT-Vorfällen, Ausfällen und Cyberangriffen bei Finanzdienstleistern und ihren IKT-Drittdienstleistern aus kuratierten seriösen Quellen und per freier Websuche ab und liefert eine Rohliste. Verwenden, wenn ein Tagesdigest, Lagebild oder Vorfallsüberblick zum Finanzsektor erstellt werden soll.
---

# Skill: Quellen abrufen (Schritt 1 von 3)

## Ziel
Eine **Rohliste** aller Kandidaten-Meldungen im Zeitfenster erstellen. In diesem Schritt nicht filtern, bewerten oder zusammenfassen, nur sammeln und belegen. Lieber zu viel als zu wenig.

## Eingaben
- **Zeitfenster**: vom Orchestrator übergeben. Standard: Vortag 07:00 Uhr bis jetzt (MEZ/MESZ). Testmodus: relativ zum Stichtag.
- **Quellenliste**: `references/quellen.txt`

## Vorgehen

1. **Prio-1-Quellen abfragen (Pflicht).** Für jede Quelle mit `Prio: 1` aus `quellen.txt`:
   - Wenn die URL direkt geöffnet werden kann, die Nachrichten-, Presse- oder Statusseite öffnen und Einträge im Zeitfenster lesen.
   - Sonst das angegebene `Suchmuster` als Websuche ausführen und die Suche auf aktuelle Ergebnisse eingrenzen (Datum des Zeitfensters in die Abfrage, z. B. „Dezember 2026“ oder das konkrete Datum).
   - Mehrere Seiten pro Quelle sind erlaubt und erwünscht, wenn die erste Seite Treffer im Zeitfenster enthält.
2. **Prio-2-Quellen abfragen.** Je Quelle eine kurze Abfrage mit dem Suchmuster.
3. **Freie Suche.** Alle Stichwortsätze `DE-1` bis `EN-7` aus `quellen.txt` ausführen, jeweils mit Datumseingrenzung auf das Zeitfenster.
4. **TOP-Kandidaten vervollständigen.** Für jeden Fund, der nach Finanzunternehmen, kritischer Funktion oder bestätigtem Angriff aussieht, mindestens eine zweite unabhängige Quelle suchen und gezielt nach fehlenden Fakten fragen: Datenabfluss ja/nein, Dauer, Zahl betroffener Kunden, betroffene Länder, Stand der Wiederherstellung.
5. **Status-Spiegel auflösen.** Findet sich ein Treffer nur auf Spiegel-Seiten (isdown.app, statusstack.com u. ä.), die Original-Statusseite des Anbieters suchen und öffnen. Gelingt das nicht, im Fund vermerken: „Spiegel der offiziellen Statusseite <Name>“.
6. **Nachverfolgen.** Für jeden Treffer aus C-Quellen oder der freien Suche gezielt nach einer Bestätigung suchen (Name des Betroffenen + „Störung“/„outage“/„Cyberangriff“ + Datum), bevorzugt bei A-Quellen (Unternehmen selbst, Behörde) und B-Quellen. Prio-3-Quellen dienen hier zur Verifikation.
7. **Zeitfenster prüfen.** Aufnehmen, wenn das **Veröffentlichungsdatum** der Meldung im Zeitfenster liegt, auch wenn das Ereignis selbst älter ist (Nachmeldung, Update). Meldungen außerhalb des Fensters nicht aufnehmen.

## Wochenmodus
Bei „Modus: Woche“ (Zeitfenster 7 Tage):
- Je Prio-1- und Prio-2-Quelle mit dem gesamten Wochenzeitraum suchen (z. B. „30. November bis 6. Dezember 2026“). Bei vielen Treffern zusätzlich tageweise suchen.
- Freie Suche wie im Tagesmodus, mit Wochenzeitraum.
- Für Vorfälle, die über mehrere Tage laufen, gezielt den **letzten Stand** suchen (behoben, Ursache, Umfang).
- Reine C-Signale (Störungsmelder, Spiegel-Seiten) nur aufnehmen, wenn sie an mindestens zwei Tagen oder zu einem bereits gefundenen Vorfall auftreten.

## Ausgabe: Rohliste
Je Fund ein Block, genau in diesem Format. Mehrere Funde zum selben Ereignis aus verschiedenen Quellen bleiben hier **getrennte Blöcke**; das Zusammenführen ist Aufgabe von Schritt 2.

```
FUND
Titel: <Originalüberschrift>
Quelle: <Name aus quellen.txt oder Domain>
Zuverlässigkeit: <A|B|C – Eigenschaft der Quelle laut quellen.txt, NICHT des Inhalts. Reuters bleibt B, auch wenn es eine Bankbestätigung zitiert; die Bestätigung gehört ins Feld unten.>
Paywall: <ja|nein|teilweise>
URL: <vollständiger Link>
Veröffentlicht: <TT.MM.JJJJ, Uhrzeit falls bekannt>
Ereignisdatum: <TT.MM.JJJJ oder "unbekannt">
Betroffene Entität: <Unternehmen/Dienst>
Kernaussage: <1–3 Sätze in eigenen Worten, nur was die Quelle sagt; bei Paywall: "nur Überschrift verfügbar">
Ursache laut Quelle: <wörtlich zugeschrieben oder "nicht genannt">
Bestätigt durch Betroffenen/Behörde: <ja|nein|unklar>
```

Am Ende der Rohliste:
`ABDECKUNG: geprüfte Quellengruppen <1–5>; nicht erreichbar/ohne Ergebnis: <Liste>`
Und eine Abdeckungsliste **jeder Prio-1-Quelle** mit Status: `<Name>: Treffer n | kein Treffer | nicht abrufbar`. Keine Quelle als geprüft melden, die nicht abgefragt wurde.

## Harte Regeln
- **Kein Fund ohne URL und Veröffentlichungsdatum.** Ist das Datum nicht ermittelbar, Fund verwerfen.
- **Keine URL erfinden oder rekonstruieren.** Nur Links verwenden, die tatsächlich in Such- oder Seitenergebnissen erschienen sind.
- Paywall-Quellen: nur Überschrift und Link, keinen Inhalt aus dem Volltext.
- Leak-Seiten und .onion-Adressen nie öffnen oder verlinken. Ransomware-Einträge nur über Tracker (ransomware.live) oder Presseberichte erfassen.
- Keine Ursachen ergänzen, die nicht in der Quelle stehen.
- Die Rohliste ist ein Zwischenergebnis. Sie wird nur ausgegeben, wenn der Orchestrator „Debug: an“ meldet.
