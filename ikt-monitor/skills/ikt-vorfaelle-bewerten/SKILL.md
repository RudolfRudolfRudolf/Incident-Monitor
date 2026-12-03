---
name: ikt-vorfaelle-bewerten
description: Schritt 2 des IKT-Lagebilds Finanzsektor. Nimmt die Rohliste aus ikt-quellen-abrufen, filtert nach Relevanz, führt Duplikate zusammen, klassifiziert in DORA-Logik (Cyber/Operativ/Drittdienstleister/Extern, Funktion, Sektor, Land) und bewertet Schweregrad und Konfidenz (hoch/mittel/niedrig). Verwenden, nachdem Meldungen zu IKT-Vorfällen im Finanzsektor gesammelt wurden.
---

# Skill: Vorfälle aufbereiten und bewerten (Schritt 2 von 3)

## Ziel
Aus der Rohliste eine **bereinigte Vorfallsliste** machen: ein Eintrag pro realem Ereignis, einheitlich klassifiziert, mit Schweregrad, Konfidenz und Einstufung (TOP / WEITERE / BEOBACHTEN / UPDATE).

## Eingaben
- Rohliste aus Schritt 1 (Blöcke `FUND`)
- Raster: `references/bewertungsraster.txt` (Teile A–F). Bei jedem Zweifel dort nachschlagen.

## Vorgehen (Reihenfolge einhalten)

1. **Relevanz filtern** nach Teil A. Jeder Fund braucht IKT-Bezug, Finanzsektor-Bezug und EU/DE-Bezug. Ausschlussliste beachten. Verworfene Funde werden nur gezählt („verworfen: n“), nicht aufgelistet; im Debug-Modus mit Kurzgrund.
2. **Duplikate zusammenführen.** Funde gehören zum selben Vorfall, wenn betroffene Entität (oder derselbe Dienstleister), Zeitraum (± 1 Tag) und Störungsbild übereinstimmen.
   - Ein Eintrag, alle Quellen gelistet, sortiert A vor B vor C, innerhalb gleicher Stufe die früheste zuerst.
   - Viele Institute, eine gemeinsame Ursache (z. B. Ausfall eines Kernbankdienstleisters oder Hyperscalers): **ein** Vorfall mit dem Dienstleister im Titel und der Liste der betroffenen Institute.
   - Widersprechen sich Quellen, beide Angaben mit Zuschreibung nennen und die Konfidenz senken (Teil D).
3. **UPDATE erkennen.** UPDATE nur, wenn über den Vorfall nachweislich schon **vor** dem Zeitfenster berichtet wurde (frühere Quelle gefunden oder Quelle verweist auf frühere Berichte) und der Fund neue wesentliche Information enthält. Wird ein älteres Ereignis im Zeitfenster erstmals öffentlich, ist es ein neuer Vorfall.
4. **Klassifizieren** nach Teil B: Kategorie, Drittdienstleister + Konzentrationsflag, Funktion(en), Sektor, Land.
   - Kategorie **nur** aus Quellenangaben. Nennt keine Quelle eine Ursache, lautet die Kategorie UNKLAR.
5. **Schweregrad** nach Teil C mit den Indikatoren I1–I7. Erfüllte Indikatoren als Begründung notieren (z. B. „I1, I3, I6“). Bei dünner Datenlage die niedrigere Stufe wählen.
6. **Konfidenz** nach Teil D. Agenturmeldungen, die mehrfach abgedruckt wurden, zählen als eine Quelle. Begründung in einem Halbsatz („bestätigt durch Unternehmen“, „nur Störungsmelder“).
7. **Einstufen** nach Teil E. BEOBACHTEN **nur** bei Konfidenz NIEDRIG. Unklare FS-Wirkung bei hoher oder mittlerer Konfidenz → WEITERE mit Vermerk „FS-Wirkung nicht belegt“. Lieferketten-Vorfälle (Teil A, A2) nicht wegen fehlender belegter Institutsauswirkung abwerten.
8. **Plausibilitätsprüfung** vor der Übergabe:
   - Hat jeder Eintrag mindestens eine URL und ein Veröffentlichungsdatum?
   - Steht nirgends eine Ursache ohne Zuschreibung?
   - Ist kein Eintrag mit Konfidenz NIEDRIG als TOP oder WEITERE eingestuft?
   - Steht kein Eintrag mit Konfidenz HOCH oder MITTEL unter BEOBACHTEN?
   - Ist kein TOP nur über Status-Spiegel belegt? Sind Open-Banking-/Aggregator-Störungen nach F11 eingestuft und gebündelt?
   - Mehr als 5 TOP? Dann jede TOP-Einstufung erneut gegen I1 und F11 prüfen.
   - Gegenprüfung nach unten: Ist jeder WEITERE- oder UPDATE-Eintrag mit Schweregrad MITTEL, Konfidenz ≥ MITTEL und DE-Bezug (oder Konzentrationsflag) als TOP bzw. +TOP eingestuft? Teil E gilt für UPDATES genauso.
   - Ist das Feld Zuverlässigkeit die Quelleneigenschaft (nicht die Bestätigungslage)?
   - Gibt es noch zwei Einträge zum selben Ereignis?

## Wochenmodus
Bei „Modus: Woche“:
- Duplikate über die **gesamte Woche** zusammenführen: ein Vorfall, auch wenn an mehreren Tagen berichtet wurde.
- Zusätzliches Feld `Verlauf:` mit Erstmeldung (Datum), wesentlichen Entwicklungen und letztem Stand (behoben / andauernd / unklar).
- Schweregrad und Konfidenz nach dem **letzten Stand** der Woche bewerten.
- UPDATE nur für Vorfälle, die vor der Woche begannen. Sonst gelten Entwicklungen innerhalb der Woche als Verlauf, nicht als UPDATE.
- Nach der Vorfallsliste ein Block `MUSTER:` mit Häufungen: Dienstleister, Kategorie, Funktion, Ursache, Land. Je Muster die Vorfall-IDs nennen; nur Muster mit mindestens zwei Vorfällen.

## Ausgabe: Vorfallsliste
```
VORFALL
ID: <laufende Nummer>
Einstufung: <TOP|WEITERE|BEOBACHTEN|UPDATE> [+TOP]
Titel: <neutral, sachlich: Wer – was – wo; kein Clickbait>
Ereignisdatum: <TT.MM.JJJJ oder Zeitraum oder "unbekannt">
Kategorie: <CYBER|OPERATIV|DRITTANBIETER|EXTERN|UNKLAR|LAGEHINWEIS|AUFSICHT>
Drittdienstleister: <ja|nein|unklar> | Konzentration: <ja|nein>
Funktion: <...>
Sektor: <...>
Land: <...>
Schweregrad: <HOCH|MITTEL|NIEDRIG> (Indikatoren: <I..>) [Datenlage dünn]
Konfidenz: <HOCH|MITTEL|NIEDRIG> – <Begründung in einem Halbsatz>
Sachverhalt: <2–4 Sätze, nur belegte Fakten, eigene Worte>
Ursache: <"laut <Quelle>: ..." oder "nicht öffentlich bekannt">
Quellen: <Name – URL – TT.MM.JJJJ [Paywall]>; ...
```
Am Ende: `STATISTIK: Funde <n> · verworfen <n> · Vorfälle <n> (TOP <n>, WEITERE <n>, BEOBACHTEN <n>, UPDATE <n>)` und die `ABDECKUNG`-Zeile aus Schritt 1 unverändert übernehmen.

## Harte Regeln
- Keine Information hinzufügen, die nicht in der Rohliste steht. Fehlt etwas Entscheidendes, gezielt nachsuchen; die neue Quelle als zusätzlichen Fund behandeln.
- Keine Spekulation über Ursachen, Täter oder Schadenshöhe.
- Schweregrad ist indikativ, keine DORA-Klassifikation.
- Die Vorfallsliste ist ein Zwischenergebnis. Sie wird nur bei „Debug: an“ ausgegeben, dann vollständig im VORFALL-Blockformat, nicht als Tabelle.
