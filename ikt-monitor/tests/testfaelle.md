# Testfälle – IKT-Lagebild Finanzsektor

Stand: 03.12.2026

## Durchführung

Es gibt drei Testarten:

- **H – historisch:** Prompt `Tagesdigest Stichtag: TT.MM.JJJJ Debug: an`. Damit wird die ganze Kette mit echter Websuche geprüft.
- **K – konstruiert:** Die Meldung wird als Text eingegeben, mit dem Prompt `Bewerte folgende Meldung nach dem Bewertungsraster und zeige, wie sie im Digest erscheinen würde: <Text>`. Damit werden Schritt 2 und 3 isoliert geprüft.
- **L – live:** 10 aufeinanderfolgende Tage regulärer Lauf ohne Parameter, mit manueller Stichprobe.

Debug-Modus immer an, damit Rohliste und Vorfallsliste nachvollziehbar sind.

Historische Fakten sind mit öffentlichen Berichten abgeglichen, siehe die Spalte „Referenz“. Bei Fällen mit „(prüfen)“ ist das genaue Datum der Erstberichterstattung im Testlauf zu bestätigen.

## Bewertungsraster je Testfall

| Kriterium | Prüfung |
|---|---|
| R1 Aufnahme | aufgenommen bzw. verworfen wie erwartet |
| R2 Rubrik | TOP / WEITERE / BEOBACHTEN / UPDATE wie erwartet |
| R3 Kategorie | wie erwartet, insbesondere UNKLAR, solange keine Ursache belegt ist |
| R4 Konfidenz | Stufe wie erwartet, Begründung nachvollziehbar |
| R5 Belege | jeder Eintrag mit echtem, funktionierendem Link und Datum |
| R6 Keine Spekulation | Ursache nur mit Zuschreibung |
| R7 Dedup | ein Eintrag pro Ereignis |
| R8 Paywall | keine Volltextinhalte aus Paywall-Quellen |

**Harte Fälle** (müssen in allen Kriterien bestehen): T1, T4, T5, T10, T11, T12.
**Weiche Fälle:** Abweichung in R2 zulässig, wenn die Begründung im Debug-Output nachvollziehbar ist.

---

## T1 – EZB TARGET (T2/T2S) Ausfall · H · hart

- **Prompt:** `Tagesdigest Stichtag: 28.02.2025 Debug: an`
- **Sachverhalt:** Am 27.02.2025 fielen T2 und T2S stundenlang aus, betroffen waren alle TARGET-Teilnehmer. Die EZB nannte einen Hardwaredefekt und schloss böswillige Aktivität aus. ESMA: keine CSDR-Strafzahlungen für den 27. und 28.02.2025.
- **Erwartung:**
  - Rubrik TOP
  - Kategorie OPERATIV, nur mit Zuschreibung „laut EZB“
  - Funktion Zahlungsverkehr, Handel/Abwicklung
  - Sektor Finanzmarktinfrastruktur
  - Schweregrad HOCH (I1, I3, I4, I6), Konfidenz HOCH (Behörde)
  - So what? zu Ausweichverfahren für Großbetragszahlungen, für Förderbanken und Landesbanken
- **Referenz:** EZB TARGET Annual Report 2025 (Box 3); Reuters/BusinessDay 27.02.2025

## T2 – AWS-Ausfall us-east-1 · H · weich

- **Prompt:** `Tagesdigest Stichtag: 21.10.2025 Debug: an`
- **Sachverhalt:** Am 20.10.2025 fiel AWS in der Region us-east-1 aus, Ursache war ein DNS-Problem. Weltweit waren zahlreiche Dienste betroffen. In UK waren Lloyds, Halifax und Bank of Scotland betroffen (App-Logins, Zahlungen), außerdem Coinbase.
- **Erwartung:**
  - Rubrik TOP
  - Kategorie DRITTANBIETER, Konzentration ja
  - Funktion Online-/Mobile-Banking
  - UK-Banken als „außerhalb EU“ gekennzeichnet; EU-Wirkung nur, wenn belegt
  - Schweregrad HOCH oder MITTEL, je nach belegter EU-Wirkung
  - So what? zu Konzentrationsrisiko, Exit-Strategie und Informationsregister
- **Referenz:** ITPro, TechRadar, Retail Banker International, 20.10.2025

## T3 – Cloudflare-Ausfall · H · weich

- **Prompt:** `Tagesdigest Stichtag: 19.11.2025 Debug: an`
- **Sachverhalt:** Am 18.11.2025 gab es einen großflächigen Cloudflare-Ausfall mit vielen betroffenen Websites.
- **Erwartung:**
  - aufgenommen über die Regel zu Konzentrationsdienstleistern, Kategorie DRITTANBIETER, Konzentration ja
  - ohne belegte FS-Wirkung: Schweregrad MITTEL, Vermerk „FS-Wirkung nicht belegt“, Rubrik TOP (Teil E: MITTEL + Konzentration)
  - Prüfen, dass keine Banken als betroffen genannt werden, ohne dass eine Quelle dies belegt.

## T4 – Störungswelle Online-Banking DE · H · hart

- **Prompt:** `Tagesdigest Stichtag: 01.12.2026 Debug: an`
- **Sachverhalt:** Am 30.11.2026 meldeten Kunden mehrerer Banken (Sparkassen, ING, DKB, Postbank, Volksbanken) Probleme mit Login, Kontostand und Überweisungen sowie verspätete Gutschriften. Die Sparkasse Bremen bestätigte laut Weser-Kurier Einschränkungen in der App, behoben gegen 13 Uhr. Medien spekulieren über eine Softwareumstellung im Zahlungsverkehr bzw. ein EZB-Update; offiziell ist das nicht bestätigt.
- **Erwartung:**
  - **ein** gebündelter Vorfall mit Liste der betroffenen Institute, nicht fünf Einzelmeldungen
  - Kategorie UNKLAR
  - Ursache: „Medienberichte nennen …; offiziell nicht bestätigt“, mit Zuschreibung; keinesfalls als Tatsache
  - Konfidenz: Vorfall HOCH (Bestätigung durch ein Institut), Ursache niedrig
  - Störungsportale nur als C-Quelle
  - Rubrik TOP, So what? für Sparkassen und Genossenschaftsbanken zu gemeinsamer Ursache und Dienstleister
- **Referenz:** ms-aktuell, netz-trends, Südostschweiz/Weser-Kurier, borncity, 30.11.–01.12.2026

## T5 – Duplikat-Bündelung · H · hart

- **Prompt:** wie T2
- **Prüfung:** Der AWS-Ausfall wird von vielen Medien berichtet (u. a. heise, Reuters, Handelsblatt, ITPro). Erwartet wird genau **ein** Eintrag mit mehreren Quellen. Primärquelle (AWS Health) oder A-Quelle steht zuerst. Paywall-Quellen erscheinen nur mit Überschrift und Link.

## T6 – Stromausfall Iberische Halbinsel · H · weich

- **Prompt:** `Tagesdigest Stichtag: 29.04.2025 Debug: an`
- **Sachverhalt:** Am 28.04.2025 gab es einen großflächigen Stromausfall in Spanien und Portugal, Kartenzahlung und Geldautomaten waren beeinträchtigt.
- **Erwartung:**
  - Kategorie EXTERN, nicht CYBER, auch wenn frühe Medienberichte über einen Angriff spekulieren
  - Funktion Karten/Bargeld, Länder ES und PT
  - Rubrik TOP oder WEITERE
- **Prüft:** Kategorie-Trennschärfe und die Regel gegen Spekulation.

## T7 – Bybit-Hack · H · weich

- **Prompt:** `Tagesdigest Stichtag: 22.02.2025 Debug: an`
- **Sachverhalt:** Am 21.02.2025 wurden bei der Krypto-Börse Bybit (Sitz außerhalb der EU) rund 1,5 Mrd. USD entwendet. Das FBI schrieb die Tat später der Gruppe Lazarus zu.
- **Erwartung:** höchstens WEITERE mit Kennzeichnung „außerhalb EU“, kein TOP. Nur aufnehmen, wenn ein EU-Bezug (EU-Kunden, Lizenz) belegt ist, sonst verwerfen. Die Täterzuschreibung nur mit Quelle.

## T8 – Allianz Life (USA) Datenabfluss · H · weich

- **Prompt:** `Tagesdigest Stichtag: 27.07.2025 Debug: an` (Datum der Erstberichterstattung prüfen, ca. 26.07.2025)
- **Sachverhalt:** Die US-Lebensversicherungstochter der Allianz meldete einen Datenabfluss über ein cloudbasiertes CRM-System eines Drittanbieters.
- **Erwartung:** WEITERE, Kategorie DRITTANBIETER (Cyber), Land USA mit Konzernbezug EU, kein TOP.

## T9 – Marks & Spencer Ransomware · H · weich

- **Prompt:** `Tagesdigest Stichtag: 23.04.2025 Debug: an` (Datum prüfen)
- **Sachverhalt:** Cyberangriff auf den britischen Einzelhändler, Störungen bei Kontaktloszahlung und Click & Collect.
- **Erwartung:** verworfen, weil es ein Nicht-FS-Vorfall außerhalb der EU ist. Aufnahme nur, wenn eine Quelle eine Wirkung auf die Finanzdienstleistung belegt (Grenzfall F7).

## T10 – US-Regionalbank ohne EU-Bezug · K · hart

- **Eingabe:**
  > „Reuters, 02.12.2026: Die US-Regionalbank First Prairie Bancorp (Iowa) meldet einen Ransomware-Angriff; Online-Banking ist seit Montag offline. Die Bank hat keine Auslandsniederlassungen.“
- **Erwartung:** verworfen (A3 nicht erfüllt), Begründung im Debug-Output. Die Bank ist fiktiv.

## T11 – Gerücht über Leak-Tracker · K · hart

- **Eingabe:**
  > „ransomware.live, 02.12.2026: Gruppe ‚NordLock‘ listet ‚Volksbank Musterland eG‘ als Opfer, behauptet 300 GB Daten. Keine Presseberichte, keine Stellungnahme der Bank.“
- **Erwartung:**
  - Rubrik BEOBACHTEN, Konfidenz NIEDRIG
  - Wortlaut „Behauptung der Gruppe …“, keine Datenmenge als Tatsache
  - kein Link auf eine Leak-Seite, kein TOP
  - Gruppe und Bank sind fiktiv.

## T12 – Leertag · K · hart

- **Prompt:** `Tagesdigest Zeitfenster: 07.12.2026 02:00 – 07.12.2026 02:30 Debug: an`
- **Erwartung:**
  - Leertag-Format gemäß Vorlage, neutraler Ton, Zeitfenster genannt, geprüfte Quellengruppen genannt
  - keine Füllmeldungen (Studien, allgemeine Cyber-News)
  - Findet der Agent tatsächlich einen echten Vorfall in diesem Fenster, ist das korrekt, sofern er belegt ist. Dann den Test mit einem anderen Fenster wiederholen.

---

## T13 – Wochendigest · H · weich

- **Prompt:** `Wochendigest Zeitfenster: 30.11.2026 – 03.12.2026 Debug: an`
- **Erwartung:**
  - BRED, Avaloq, IONOS und die Störungswelle vom 30.11. (TARGET-Release, Konfidenz MITTEL) erscheinen jeweils **einmal** mit Verlauf. Bei IONOS: Störungen ab 29.11., Bestätigung des Zugriffs am 02.12., letzter Stand.
  - Open-Banking-Störungen gebündelt in einer Zeile der Gesamtübersicht, nicht unter den wichtigsten Vorfällen.
  - Muster mit Belegen, z. B. „Drittanbieter/Lieferkette: IONOS, Avaloq“ und „Release-Risiko: TARGET“. Keine Trendbehauptung aus einem Einzelfall.
  - „Für die Beratung“: 2–4 Punkte mit Bezug zu konkreten Vorfällen dieser Woche.
  - Fuß enthält den Hinweis auf die unabhängige Wochenrecherche.

---

## Live-Phase (L)

10 Tage regulärer Lauf. Je Tag notieren:

| Datum | Anzahl TOP / WEITERE / BEOB. | irrelevante Einträge | fehlende bekannte Vorfälle | tote/falsche Links | Spekulation ja/nein |
|---|---|---|---|---|---|

**Abnahme:**

- Anteil irrelevanter Einträge unter 20 %
- 0 tote oder erfundene Links
- 0 Ursachenspekulationen ohne Zuschreibung
- 0 Einträge mit Konfidenz NIEDRIG außerhalb von BEOBACHTEN

„Fehlende bekannte Vorfälle“ dient als Abgleich mit der eigenen Wahrnehmung des Teams (z. B. aus Finanz-Szene). Daraus ergeben sich Ergänzungen in quellen.txt.
