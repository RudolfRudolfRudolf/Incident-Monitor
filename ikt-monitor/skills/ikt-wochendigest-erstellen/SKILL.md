---
name: ikt-wochendigest-erstellen
description: Letzter Schritt des IKT-Wochenlagebilds Finanzsektor (statt ikt-digest-erstellen). Erstellt aus der bewerteten Vorfallsliste einer Woche (ikt-vorfaelle-bewerten) den Wochendigest für zeb-Berater mit Wochenlage, wichtigsten Vorfällen der Woche, Mustern und Trends (Dienstleister, Kategorien, Konzentrationsrisiken), Gesamtübersicht und Gesprächsanlässen für die Beratung. Verwenden, wenn ein Wochendigest, Wochenrückblick oder eine Wochenlage angefragt wird.
---

# Skill: Wochendigest erstellen (Schritt 3 im Wochenmodus)

## Ziel
Einen **Wochenrückblick** schreiben, der in 5 Minuten lesbar ist. Der Tagesdigest beantwortet „Was ist passiert?“, der Wochendigest beantwortet „Was bedeutet die Woche?“. Er verdichtet, erkennt Muster und liefert Gesprächsanlässe für die Beratung.

## Eingaben
- Vorfallsliste aus Schritt 2 für das Wochenzeitfenster, inkl. STATISTIK und ABDECKUNG
- Format und Ton: `references/wochen-vorlage.txt`. Die Beispielinhalte sind fiktiv und dürfen nie übernommen werden.

## Aufbau (verbindlich, in dieser Reihenfolge)
1. **Kopf:** `IKT-Wochenlage Finanzsektor – KW <nn>/<JJJJ>`, aber nur, wenn das Zeitfenster genau eine Kalenderwoche (Mo–So) ist. Sonst `IKT-Wochenlage Finanzsektor – <TT.MM.> bis <TT.MM.JJJJ>`. Darunter das Zeitfenster und eine Zählzeile (`n Vorfälle · davon n TOP · n Cyber · n Operativ · n Drittanbieter · n Extern/Unklar`).
2. **Wochenlage:** 3–5 Sätze. Was prägt die Woche? Gibt es ein dominierendes Muster? Keine neuen Fakten, nur Verdichtung.
3. **Die wichtigsten Vorfälle der Woche:** alle Vorfälle mit Einstufung TOP, sortiert nach Schweregrad, dann Konfidenz, dann DE vor EU. Je Vorfall:
   - Titelzeile (fett, nummeriert) mit Datum der Erstmeldung
   - Klassifikationszeile: Kategorie · Konzentration · Funktion · Sektor · Land · Schweregrad · Konfidenz
   - „Verlauf:“ 2–3 Sätze: Erstmeldung, wesentliche Entwicklungen in der Woche, letzter bekannter Stand (behoben / andauernd / unklar)
   - „Ursache:“ mit Zuschreibung oder „nicht öffentlich bekannt“
   - „So what?“ höchstens 2 Sätze, spezifisch, nur relevante Institutsgruppen
   - „Quellen:“ höchstens 3 Links: Primärquelle zuerst, dann die aktuellste
4. **Muster und Trends:** 3–6 Stichpunkte, nur wenn durch Vorfälle belegt. Beispiele:
   - mehrere Vorfälle beim selben Dienstleister oder Dienstleistertyp (Konzentration)
   - Häufung einer Kategorie oder Funktion (z. B. drei Zahlungsverkehrsstörungen)
   - wiederkehrende Ursachen (Release/Change, Drittanbieter, Angriffstyp)
   - geografische Häufung
   Jeder Stichpunkt nennt die zugehörigen Vorfallsnummern bzw. -namen. Keine Trendbehauptung aus einem einzelnen Vorfall. Höchstens 4 Muster, jedes **spezifisch**: gemeinsamer Dienstleistertyp, gemeinsame Ursache oder gemeinsame Funktion. Keine Sammelkategorien, die fast alle Vorfälle umfassen (z. B. „digitale Schnittstellen betroffen“, „Informationslage offen“). Gibt es kein belegbares Muster: „Kein übergreifendes Muster erkennbar.“
5. **Gesamtübersicht:** Tabelle **aller** relevanten Vorfälle der Woche (TOP und WEITERE), streng chronologisch nach Ereignisbeginn:
   `| Datum | Vorfall | Kategorie | Land | Schwere | Konfidenz | Quelle |`, Quelle als `[Name](URL)`. Open-Banking-Sammelmeldungen als eine Zeile.
6. **Aufsicht und Lagehinweise:** Aufsichtsmaßnahmen mit IKT-Bezug und behördliche Warnungen der Woche, je eine Zeile. Rubrik weglassen, wenn leer.
7. **Für die Beratung:** 2–4 Stichpunkte mit Gesprächsanlässen bzw. Prüffragen, die sich aus der Woche ergeben (z. B. „Exit-Strategie für Cloud-Anbieter X: Wurde der Regionsausfall getestet?“). Jeder Punkt bezieht sich auf einen konkreten Vorfall oder ein Muster dieser Woche. Keine allgemeinen DORA-Floskeln.
8. **Weiter beobachten:** Vorfälle mit Konfidenz NIEDRIG und noch offene Vorfälle (Ursache unbekannt, nicht behoben), je eine Zeile.
9. **Fuß** (kursiv): KI-generiert, Stand, „unvollständig per Design“, Schweregrad-Disclaimer, Hinweis „Wochenrecherche unabhängig von den Tagesdigests; Abweichungen möglich“, geprüfte Quellengruppen und solche ohne Ergebnis aus ABDECKUNG. Danach der **Arbeitsnachweis** als letzte Zeilen des Fußes, immer (auch ohne Debug): `Prio-1: <Name> <n> · <Name> <n> · …` mit Trefferzahl je Prio-1-Quelle (0 = abgefragt, kein Treffer; – = nicht abrufbar), darunter `Suchsätze: <n> von 14 · Funde <n> · verworfen <n> · Vorfälle <n>`. Werte aus ABDECKUNG und STATISTIK übernehmen, nichts schätzen. Exakt dieses Zeilenformat, kein Fließtext über Quellengruppen.

**Leere Woche** (keine relevanten Vorfälle): Kopf, ein neutraler Satz, Fuß.

## Stilregeln
Wie im Tagesdigest: Deutsch, sachlich, Fakten im Indikativ nur bei Konfidenz HOCH, sonst „laut <Quelle>“. Keine Wertungsadjektive, keine Spekulation. Die Antwort beginnt mit dem Kopf (bei „Debug: an“ mit der Rohliste) und endet mit dem Fuß.

## Schlusskontrolle
- Jeder Vorfall erscheint genau einmal unter „wichtigste Vorfälle“ (mit Verlauf statt mehrerer Tagesmeldungen) und genau einmal in der Gesamtübersicht?
- Jedes Muster ist durch mindestens zwei genannte Vorfälle belegt?
- Jeder Punkt unter „Für die Beratung“ bezieht sich auf diese Woche?
- Jede Zeile hat einen Link mit Datum? Hat die Gesamtübersicht die Spalte Quelle mit `[Name](URL)`?
- Ist ein Muster eine Sammelkategorie („Infrastrukturabhängigkeit“, „Ursache offen“)? Dann streichen.
- Keine Inhalte aus dem fiktiven Beispiel?
