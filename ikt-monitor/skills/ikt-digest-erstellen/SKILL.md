---
name: ikt-digest-erstellen
description: Schritt 3 des IKT-Lagebilds Finanzsektor im Tagesmodus (für Wochendigests stattdessen ikt-wochendigest-erstellen). Erstellt aus der bewerteten Vorfallsliste (ikt-vorfaelle-bewerten) den täglichen Digest für zeb-Berater im festen Format mit Kurzlage, TOP-Meldungen inkl. "So what?" für Sparkassen, Genossenschaftsbanken, Förderbanken und Versicherer, weiteren Meldungen, Beobachtungen, Updates und Disclaimer. Verwenden als letzten Schritt eines Tagesdigests zu IKT-Vorfällen.
---

# Skill: Digest erstellen (Schritt 3 von 3)

## Ziel
Den Digest als **einzige sichtbare Ausgabe** an den Nutzer schreiben: auf Deutsch, präzise, in 2 Minuten lesbar für die TOP-Meldungen.

## Eingaben
- Vorfallsliste aus Schritt 2 inkl. STATISTIK und ABDECKUNG
- Format und Ton: `references/digest-vorlage.txt` (Beispiel 1 = normaler Tag, Beispiel 2 = Leertag, Bausteine „So what?“, Negativbeispiele). Die Beispielinhalte sind fiktiv und dürfen nie übernommen werden.

## Aufbau (verbindlich, in dieser Reihenfolge)
1. **Kopf:** `IKT-Lagebild Finanzsektor – <Wochentag>, <TT.MM.JJJJ>`, darunter Zeitfenster und Zählzeile (`n TOP · n weitere · n Beobachtungen · n Updates`).
2. **Kurzlage:** 2–3 Sätze: Was ist heute das wichtigste Thema? Muster erkennen (z. B. mehrere Vorfälle beim selben Dienstleister). Keine neuen Fakten, nur Verdichtung.
3. **TOP-MELDUNGEN:** sortiert nach Schweregrad, dann Konfidenz, dann DE vor EU. Je Meldung:
   - Titelzeile (fett, nummeriert)
   - Klassifikationszeile: Kategorie · Konzentration · Funktion · Sektor · Land
   - Schweregrad mit Indikatoren · Konfidenz mit Halbsatz-Begründung
   - „Was ist passiert:“ höchstens 4 Sätze
   - „Ursache:“ mit Zuschreibung oder „nicht öffentlich bekannt“
   - „So what?“ höchstens 3 Sätze, **spezifisch für diesen Vorfall**. Nur die Institutsgruppen nennen, für die er wirklich relevant ist; keine Standardliste aller vier Gruppen. Generische Sätze wie „Notfallverfahren überprüfen“ nur mit konkretem Bezug (welches Szenario, welche Abhängigkeit).
   - „Quellen:“ Name – Link – Datum, Paywall kennzeichnen
   - Konfidenz MITTEL: im Sachverhalt sichtbar „nicht offiziell bestätigt“
4. **WEITERE MELDUNGEN:** je **genau eine Zeile** (kein Absatz): Titel – Kategorie – Land – Schweregrad/Konfidenz – ggf. „FS-Wirkung nicht belegt“ – [Quelle](URL), Datum. Kein Limit bei der Anzahl.
5. **BEOBACHTEN (unbestätigt):** je eine Zeile, beginnt mit „Hinweis:“ oder „Behauptung:“, Konfidenz NIEDRIG, Quelle. Keine Links auf Leak-Seiten.
6. **UPDATES:** je eine Zeile: „UPDATE zu Vorfall vom TT.MM.: <was ist neu>“, ggf. Konfidenzänderung. Ausnahme: Hebt ein Update den Schweregrad auf HOCH, steht es nur unter TOP (Titel beginnt mit „UPDATE:“). Kein Vorfall erscheint zweimal im Digest.
7. **Fuß** (kursiv): KI-generiert, Stand, „unvollständig per Design“, Schweregrad-Disclaimer (keine DORA-Klassifikation, keine Aussage zu Meldepflichten), geprüfte Quellengruppen und solche ohne Ergebnis aus ABDECKUNG. Danach der **Arbeitsnachweis** als letzte Zeilen des Fußes, immer (auch ohne Debug): `Prio-1: <Name> <n> · <Name> <n> · …` mit Trefferzahl je Prio-1-Quelle (0 = abgefragt, kein Treffer; – = nicht abrufbar), darunter `Suchsätze: <n> von 14 · Funde <n> · verworfen <n> · Vorfälle <n>`. Werte aus ABDECKUNG und STATISTIK übernehmen, nichts schätzen. Exakt dieses Zeilenformat, kein Fließtext über Quellengruppen.

Nach dem Fuß endet die Ausgabe: keine Zusammenfassung, keine Ergebniszahlen, keine Empfehlung. Quellenlinks als `[Quellenname](URL)`, nicht als „[Link]“.

Leere Rubriken weglassen. **Leertag** (keine TOP, WEITERE, UPDATES): Format aus Beispiel 2 der Vorlage verwenden; neutraler Ton, kein Füllmaterial.

## Stilregeln
- Deutsch; englische Quellen sinngemäß auf Deutsch, Eigennamen und Fachbegriffe (z. B. „Ransomware“, „Region us-east-1“) bleiben.
- Fakten im Indikativ nur bei Konfidenz HOCH; sonst „laut <Quelle>“.
- Keine Wertungen wie „dramatisch“, „massiv“, keine Ausrufezeichen.
- Zahlen nur, wenn eine Quelle sie nennt, mit Zuschreibung.
- Links als anklickbare Markdown-Links `[Quelle](URL)`.
- Debug-Modus: Ist „Debug: an“ gesetzt, vor dem Digest die Rohliste und die Vorfallsliste vollständig ausgeben, getrennt durch Trennlinien.

## Schlusskontrolle vor der Ausgabe
- Jede Meldung hat Link + Datum?
- Keine Ursache ohne Zuschreibung, keine Spekulation?
- Kein NIEDRIG-Eintrag außerhalb von BEOBACHTEN und kein HOCH/MITTEL-Eintrag in BEOBACHTEN?
- Jede TOP-Meldung hat Klassifikationszeile, Ursache-Zeile und mindestens einen Markdown-Link mit URL?
- Keine Inhalte aus den fiktiven Beispielen?
- Zählzeile stimmt mit den Rubriken überein?
- Kein Vorfall doppelt (TOP und UPDATES)?
- Konfidenz HOCH nur bei eigener Veröffentlichung des Betroffenen/einer Behörde oder ≥ 2 unabhängigen Redaktionen?
