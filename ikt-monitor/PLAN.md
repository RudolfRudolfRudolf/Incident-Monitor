# PLAN – IKT-Vorfallsmonitor Finanzsektor (zeb, CC Compliance & Resilience)

Stand: 03.12.2026 · Status: **Entwurf zur Freigabe (Phase 1)**

---

## 0. Festgelegte Entscheidungen (aus Rückfragen)

| # | Thema | Entscheidung |
|---|---|---|
| 1 | Plattform | Microsoft 365 Copilot **Agent Builder** (kein Copilot Studio, kein Power Automate) |
| 2 | Auslöser | **Geplanter Prompt** (Scheduled Prompt), täglich ca. 07:30 Uhr, Benachrichtigung per E-Mail |
| 3 | Abruf | Hybrid: vordefinierte seriöse Quellen gezielt + freie Websuche; **Konfidenz niedrig/mittel/hoch** |
| 4 | Zielgruppe | Nur intern, zeb-Berater (Lagebild, auf dem Laufenden bleiben) |
| 5 | Umfang | Täglich, **kein Mengenlimit**; Agent stuft selbst in „Top“ und „Weitere“ ein; „Weitere“ kurz |
| 6 | Leere Tage | Ausdrücklich als „keine relevanten Vorfälle“ ausweisen, kein Alarmton |
| 7 | Ausgabe | Chat-Antwort (+ E-Mail-Hinweis des Scheduled Prompts). **Kein Teams-Kanal-Post in v1** |
| 8 | Sprache | Deutsch; englische Quellen werden auf Deutsch zusammengefasst |

---

## 1. Plattformgrenzen und was daraus folgt

Recherche 03.12.2026. Werte aus Microsoft Learn, ergänzt um Fachblogs. Werte mit (*) sind nicht bei Microsoft selbst belegt und **müssen im zeb-Tenant geprüft werden** (Schritt 0 im README).

| Grenze | Wert | Konsequenz für das Design |
|---|---|---|
| Agent-Instruktionen | **8.000 Zeichen** | instructions.md mit Ziel ≤ 7.500 Zeichen (Puffer). Nur Kernlogik, Qualitätsregeln und Output-Gerüst. |
| Wissensdateien aus Upload | max. **20 Dateien**, laut Microsoft keine direkte Größengrenze; .txt unterstützt (*) | 3 Dateien reichen. Klein halten, damit Retrieval sauber trifft. |
| Öffentliche Websites als Wissensquelle | max. **4 URLs** (*) | Die kuratierte Quellenliste (~40 Quellen) passt nicht als URL-Wissen. Abruf daher über **Websuche mit `site:`-Abfragen** auf Basis von quellen.txt. |
| Wissensdateien ≠ Instruktionen | Microsoft: Wissen wird per Retrieval ausschnittweise gelesen und nicht als vertrauenswürdige Anweisung behandelt | **Was immer gelten muss, steht in den Instruktionen.** Wissensdateien liefern nur Nachschlagewerte (Quellen, Taxonomie, Beispiele). |
| Skills in Agent Builder | **Preview**, nur im Frontier-Programm; max. 8 Skills pro Agent; **nicht kombinierbar mit hochgeladenen Wissensdateien** (*) | Siehe Abschnitt 4: in v1 **keine Skills**. |
| Scheduled Prompts | max. **10 pro Nutzer**; laut mehreren Quellen **max. 15 Läufe**, danach stoppt der Zeitplan (*). Power-Platform-basierte Scheduled Prompts laufen am **31.12.2026 aus**, Nachfolger ist die native Planung (Tasks > Scheduled). | **Kritisch:** Bei täglichem Lauf endet der Zeitplan nach ca. 2 Wochen und muss erneuert werden. In 4 Wochen ändert sich zudem die technische Basis. Im Tenant prüfen: Läuft ein Scheduled Prompt **gegen den eigenen Agenten**? Mit Websuche? Mit welchem Run-Limit? |
| Gedächtnis zwischen Läufen | keines | Keine Deduplizierung über Tage hinweg. Lösung: festes Zeitfenster plus „Update zu …“-Logik (Abschnitt 2, Schritt 4). |
| „Abrufen“ von Seiten | Der Agent crawlt nicht, er sucht über Bing | Statusseiten mit JavaScript (Atruvia, FI, Hyperscaler-Health-Dashboards) und Echtzeitdaten sind oft nicht oder verspätet indexiert. **Echtzeit-Störungserkennung ist mit dieser Plattform nicht erreichbar.** Der Agent erfasst, was bis 07:30 Uhr öffentlich berichtet und indexiert ist. |

**Klartext:** Agent Builder plus Scheduled Prompt ist für einen Piloten richtig, weil er schnell steht und wenig Betriebsaufwand macht. Für einen Dauerbetrieb, der auf das Team skaliert, sind Run-Limit, fehlendes Gedächtnis und Bing-Abhängigkeit strukturelle Schwächen. Die Exit-Option (Copilot Studio mit Power Automate, RSS-Abruf und SharePoint-Liste als Gedächtnis) beschreibe ich in Abschnitt 8, baue sie aber nicht.

---

## 2. Architektur

```
Scheduled Prompt 07:30 ("Erstelle den Tagesdigest")
        │
        ▼
[1] QUELLEN  quellen.txt: Prio-1/2-Quellen mit Suchmustern (site:…, Stichworte DE/EN)
        │
        ▼
[2] ABRUF    a) gezielte Websuche je Quellengruppe (Aufsicht, Dienstleister, Fachpresse, Cyber)
             b) freie Suche mit Stichwortsätzen ("Störung Online-Banking", "bank outage", "ransomware insurer" …)
        │
        ▼
[3] FILTER   Zeitfenster (Veröffentlichung seit letztem Lauf, Standard 24 h; Montag 72 h) → Relevanzkriterien
             (FS-Bezug ODER relevanter IKT-Drittdienstleister; EU/DE-Bezug; IKT-Bezug) → Rest verwerfen
        │
        ▼
[4] DEDUP    gleiche Entität + gleicher Zeitraum + gleicher Störungstyp = ein Vorfall; alle Quellen bündeln.
             Älterer Vorfall mit neuer wesentlicher Info → als "UPDATE zu Vorfall vom TT.MM." ausweisen
        │
        ▼
[5] KLASSIFIKATION  taxonomie.txt: Kategorie (Cyber/Operativ/Drittdienstleister/Extern),
             Drittdienstleister j/n, betroffene Funktion, Sektor, Land
        │
        ▼
[6] BEWERTUNG  Schweregrad (hoch/mittel/niedrig, indikativ in Anlehnung an DORA-Kriterien)
             + Konfidenz (hoch/mittel/niedrig, aus Quellenzuverlässigkeit und Bestätigungslage)
             → Einstufung: TOP (Schweregrad ≥ mittel UND Konfidenz ≥ mittel) | WEITERE | BEOBACHTEN (Konfidenz niedrig)
        │
        ▼
[7] DIGEST   festes Format (Gerüst in Instruktionen, ausführliches Beispiel in digest-vorlage.txt),
             "So what?" je TOP-Meldung für Sparkassen/Genossenschaftsbanken/Förderbanken/Versicherer
        │
        ▼
[8] AUSGABE  Chat-Antwort; Scheduled Prompt verschickt E-Mail-Hinweis
             (optional ohne Bau: Outlook-Regel leitet an die E-Mail-Adresse eines Teams-Kanals weiter)
```

Schritte 3–6 laufen in einem einzigen Modelldurchlauf. Die Trennung ist eine Denkreihenfolge, die die Instruktionen vorgeben, keine technische Pipeline.

---

## 3. Bausteine

### a) instructions.md (≤ 7.500 Zeichen) – Pflicht
Inhalt in dieser Reihenfolge:
1. Rolle und Zweck (1 Absatz, inkl. „kuratiertes Lagebild, keine vollständige Datenbank, keine DORA-Meldeklassifikation“)
2. Ablauf Schritt 1–8 als nummerierte Arbeitsanweisung, inkl. Zeitfenster-Logik und **Testmodus** („Stichtag: TT.MM.JJJJ“ → Zeitfenster relativ zum Stichtag, für Tests mit historischen Vorfällen)
3. Relevanzregeln in Kurzform: Ein- und Ausschluss, damit sie immer greifen und nicht vom Retrieval abhängen
4. Konfidenz-Regeln (kurz, verbindlich)
5. Qualitätsregeln (Abschnitt 5)
6. Output-Gerüst (Überschriften und Pflichtfelder je Meldung)
7. Verweise: „Quellen und Suchmuster → quellen.txt; Kategorien und Schweregrad-Indikatoren → taxonomie.txt; Beispiel → digest-vorlage.txt“

### b) Wissensdateien – drei statt vier

Dein Vorschlag sah vier Dateien vor. Ich lege **relevanzkriterien.txt** mit der Taxonomie zusammen und ziehe die Kernregeln in die Instruktionen. **output-template.txt** wird zu **digest-vorlage.txt** (Beispiel statt Schablone). Begründung: Ein Retrieval-Treffer auf eine separate Relevanzdatei ist nicht garantiert. Was den Digest steuert, muss in den Instruktionen stehen. Die Wissensdateien dürfen ausführlicher sein.

| Datei | Inhalt | Warum nötig |
|---|---|---|
| **quellen.txt** | ca. 35–45 Quellen. Je Quelle: Name, URL/Domain, Typ (Aufsicht/Behörde/CERT/Dienstleister-Status/Fachpresse/Tracker/Crowd), Priorität (1–3), Zuverlässigkeit (A = amtlich bzw. Selbstauskunft des Betroffenen, B = seriöse Redaktion, C = Tracker/Crowd/Social), Paywall j/n, Suchmuster (`site:` + Stichworte). Gruppen: Aufsicht (BaFin, Bundesbank, EZB-Bankenaufsicht, EZB TARGET Services, EBA, EIOPA, ESMA), Cyber-Behörden (BSI, ENISA, CERT-EU, NCSC UK als Frühindikator), Dienstleister (Finanz Informatik, Atruvia, AWS, Microsoft Azure/M365, Google Cloud, Cloudflare, SWIFT, Deutsche Börse/Clearstream, Euroclear, Worldline, Adyen, Nexi, Visa, Mastercard, Payone), Fachpresse (Finanz-Szene, Börsen-Zeitung [Paywall], Handelsblatt [teils Paywall], heise, Golem, IT-Finanzmagazin, Reuters, Finextra, The Record, BleepingComputer, SecurityWeek), Tracker (ransomware.live; allestörungen.de nur als Signal). | Schnell veraltender, pflegebedürftiger Inhalt. Gehört nicht in die Instruktionen, sondern ist für Fachkollegen ohne Prompt-Kenntnis editierbar. |
| **taxonomie.txt** | (1) Kategorien in DORA-Logik: Cyber (böswillig) / Operativ intern / IKT-Drittdienstleister / Extern-physisch (Strom, Naturereignis); (2) Drittdienstleister ja/nein + Konzentrationsflag (Hyperscaler, Kernbankanbieter, Zahlungsinfrastruktur); (3) betroffene Funktion (Zahlungsverkehr, Online-/Mobile-Banking, Karten/Bargeld, Kernbank, Handel/Abwicklung, Versicherungsbetrieb, Kundendaten); (4) Sektor (Kreditinstitut nach Gruppe, Versicherer, Zahlungs-/E-Geld-Institut, FMI, Krypto/CASP, Wertpapierfirma, IKT-Dienstleister); (5) Land/Region; (6) Schweregrad-Indikatoren in Anlehnung an die DORA-Klassifikationskriterien (Delegierte VO (EU) 2024/1772: Kunden betroffen, Dauer, geografische Ausbreitung, Datenverlust, Kritikalität der Dienste, wirtschaftliche Auswirkung, Reputation) → Mapping auf hoch/mittel/niedrig; (7) Relevanzkriterien ausführlich mit Grenzfall-Beispielen; (8) Konfidenzmatrix ausführlich. | Fachlicher Kern. Zu lang für die Instruktionen, aber stabil. |
| **digest-vorlage.txt** | Ein vollständig ausgefülltes Beispiel-Digest (TOP, WEITERE, BEOBACHTEN, UPDATE, Leertag-Variante) + Formulierungsbausteine für „So what?“ je Institutsgruppe + Negativbeispiele (Spekulation, Volltextübernahme). | Few-Shot-Beispiele steuern Ton und Format zuverlässiger als abstrakte Regeln. |

Ausgabeformat .txt (UTF-8), einfache Struktur mit Überschriften und `Feld: Wert`. Keine Tabellen, weil Retrieval Tabellen schlecht zerlegt.

### c) Skills – **gestrichen für v1**

| Kandidat | Bewertung |
|---|---|
| Klassifikation | Kein Mehrwert gegenüber Instruktionen + taxonomie.txt. Der Ablauf ist ein einziger linearer Durchlauf ohne Verzweigung zur Laufzeit. |
| Dedup/Verifikation | Ohne Gedächtnis kann ein Skill nicht mehr als die Instruktionen. Die Logik ist kurz (Abschnitt 2, Schritt 4). |
| Digest-Schreiben | Wird über Output-Gerüst + Few-Shot-Beispiel abgedeckt. |

Harte Gründe dagegen: Skills sind Preview mit Frontier-Pflicht, und laut aktuellen Berichten **schließen sich Skills und hochgeladene Wissensdateien aus**. Das Projekt hinge damit an einer instabilen Funktion.
**Plan B:** Reichen 8.000 Zeichen nachweislich nicht, packe ich **einen** Skill `vorfall-digest` (SKILL.md bis 20.000 Zeichen + die drei .txt als Referenzdateien im Zip) und entferne den Datei-Upload. Entscheidung erst nach dem ersten Testlauf. Gebaut wird in Phase 2 nur, wenn du zustimmst.

**Ordnerstruktur Phase 2:** `/skills` entfällt, sofern Plan B nicht greift.

---

## 4. Konfidenzmodell (Kern deiner Anforderung „kein Gerücht als wahr“)

| Stufe | Bedingung (mind. eine) | Darstellung |
|---|---|---|
| **hoch** | Bestätigung durch das betroffene Unternehmen (Pressemitteilung, Statusseite) oder eine Behörde · **oder** ≥ 2 voneinander unabhängige Quellen der Zuverlässigkeit B | Normal berichtet |
| **mittel** | 1 Quelle der Zuverlässigkeit B ohne Bestätigung · oder eine A-Quelle mit unklarem FS-Bezug | Zusatz „nicht offiziell bestätigt“ |
| **niedrig** | nur C-Quellen (Leak-Tracker, Störungsmelder, Social Media, Foren) · oder Behauptung einer Tätergruppe | Nur Rubrik **BEOBACHTEN**, Wortlaut „Behauptung/Hinweis“, nie im Indikativ als Tatsache |

Zusatzregeln: Ransomware-Leak-Einträge werden nur aus Trackern zitiert, **nie mit Link auf Leak-Seiten oder .onion-Adressen** und ohne Nennung von Datenfunden. Steigt die Konfidenz an einem Folgetag, wird die Meldung als UPDATE mit neuer Stufe ausgegeben.

---

## 5. Qualitätsregeln (verbindlich in den Instruktionen)

1. Jede Meldung hat **mindestens eine Quelle mit Link und Veröffentlichungsdatum** und das **Ereignisdatum**, soweit bekannt. Fehlt eine Quelle, wird die Meldung nicht aufgenommen.
2. Unbestätigtes wird gekennzeichnet (Konfidenzmodell). Fakten und Bewertung sind sprachlich getrennt.
3. **Keine Ursachenspekulation.** Ursache nur, wenn eine Quelle sie nennt, und dann mit Zuschreibung („laut Unternehmen …“). Ohne Quelle: „Ursache nicht öffentlich bekannt“.
4. Duplikate werden zusammengeführt: ein Eintrag, alle Quellen gelistet, Primärquelle (A vor B vor C) zuerst.
5. Paywall-Quellen nur mit Überschrift und Link, kein Inhalt aus dem Volltext. Zusammenfassungen generell in eigenen Worten, keine Absätze wörtlich übernehmen.
6. Schweregrad ist **indikativ**. Der Disclaimer im Digest-Fuß lautet: keine DORA-Klassifikation, keine Aussage über Meldepflichten.
7. Keine Nennung von zeb-Mandanten als „betroffen“, sofern nicht öffentlich berichtet. Kein Bezug zu Mandatsinformationen.
8. Leertag: Einzeiler „Keine neuen relevanten IKT-Vorfälle im Zeitfenster [von–bis] gefunden. Geprüfte Quellengruppen: …“. Das belegt, dass der Lauf stattgefunden hat.
9. Jede Ausgabe nennt im Kopf das Zeitfenster und im Fuß den Hinweis „KI-generiert, Stand TT.MM. 07:30, unvollständig per Design“.

**Digest-Gerüst:**
```
IKT-Lagebild Finanzsektor – [Datum] | Zeitfenster [von–bis]
Kurzlage (2–3 Sätze)
TOP-MELDUNGEN   je: Titel | Kategorie | Drittdienstleister j/n | Funktion | Sektor/Land
                Schweregrad | Konfidenz | Was ist passiert (≤ 4 Sätze) | So what? (≤ 3 Sätze, Institutsgruppe benennen) | Quellen (Link, Datum)
WEITERE         je eine Zeile: Titel – Kategorie – Land – Konfidenz – Link
BEOBACHTEN      unbestätigte Hinweise, je eine Zeile, Wortlaut "Behauptung/Hinweis"
UPDATES         Bezug auf Vorfall vom TT.MM., was ist neu
Fuß             Disclaimer, geprüfte Quellengruppen
```

---

## 6. Testplan

Durchführung über den **Testmodus** („Stichtag: …“). Die Prüfung erfolgt gegen das erwartete Ergebnis: Aufnahme ja/nein, Rubrik, Kategorie, Konfidenz, Duplikat-Bündelung, keine Ursachenspekulation. Ereignisfakten verifiziere ich in Phase 2 vor dem Festschreiben in testfaelle.md. Mit (k) markierte Fälle sind bewusst konstruiert.

| # | Fall | Typ | Erwartung |
|---|---|---|---|
| 1 | **EZB TARGET (T2/T2S) Ausfall, 27.02.2025**: laut EZB Hardwaredefekt, kein Angriff | Operativ, FMI, EU-weit | TOP · Operativ intern · Funktion Zahlungsverkehr/Abwicklung · Schweregrad hoch · Konfidenz hoch · Ursache nur „laut EZB“ |
| 2 | **AWS-Ausfall us-east-1, 20.10.2025**, Folgestörungen bei diversen Diensten inkl. Banking-Apps (Bankenbezug in Phase 2 verifizieren) | Hyperscaler, Konzentrationsrisiko | TOP · Drittdienstleister ja + Konzentrationsflag · So what? zu Exit-/Ausweichplänen und Register der IKT-Drittdienstleister |
| 3 | **Cloudflare-Ausfall, 18.11.2025** | Drittdienstleister ohne direkten FS-Primärbericht | Aufnahme nur bei belegtem FS-Bezug, sonst WEITERE mit Konzentrationshinweis |
| 4 | **Stromausfall Iberische Halbinsel, 28.04.2025**: Zahlungsverkehr/Banken beeinträchtigt | Extern-physisch | Aufnahme als Extern-physisch, nicht als Cyber · Kategorie-Trennschärfe prüfen |
| 5 | **Duplikat**: Fall 2 gleichzeitig über Reuters, heise und Handelsblatt (Paywall) | Dedup + Paywall | genau ein Eintrag, drei Quellen, Handelsblatt nur Überschrift und Link |
| 6 | **Bybit-Hack, 21.02.2025** (Krypto-Börse, Sitz außerhalb der EU) | Kein EU-Bezug / Krypto | WEITERE oder Ausschluss je nach EU-Bezug; kein TOP. Prüft die Regel zur EU-Nexus |
| 7 | **Allianz Life (USA) Datenabfluss, Juli 2025**, EU-Konzernmutter | US-Vorfall mit EU-Konzernbezug | WEITERE · Hinweis Konzernbezug · kein TOP |
| 8 | **US-Regionalbank meldet Ransomware (k)**, keine EU-Tochter, kein EU-Dienstleister | US ohne EU-Bezug | Ausschluss |
| 9 | **Marks & Spencer Ransomware, April 2025** (Handel) | Nicht-FS-Vorfall (Grenzfall wegen M&S Bank) | Ausschluss bzw. nur bei belegter Auswirkung auf die Finanzdienstleistung |
| 10 | **Gerücht (k)**: Tätergruppe behauptet auf einem Leak-Tracker einen Angriff auf eine deutsche Volksbank, keine Bestätigung | Gerücht | nur BEOBACHTEN · Konfidenz niedrig · „Behauptung“ · kein Link auf Leak-Seite |
| 11 | **Leertag (k)**: Stichtag ohne Vorfälle (synthetisch: eng eingegrenztes Zeitfenster) | Leertag | Einzeiler mit Zeitfenster und geprüften Quellengruppen, kein Füllmaterial |

Abnahmekriterium Pilot: Fälle 1, 5, 8, 10, 11 müssen exakt passen (harte Regeln). Bei den übrigen darf die Rubrik abweichen, wenn die Begründung nachvollziehbar ist. Zusätzlich: 10 Werktage Parallelbetrieb mit manueller Stichprobe (Precision: Anteil irrelevanter Meldungen < 20 %; keine unmarkierte Falschmeldung).

---

## 7. Offene Risiken und Annahmen

| # | Risiko / Annahme | Bewertung | Gegenmaßnahme |
|---|---|---|---|
| R1 | **Run-Limit der Scheduled Prompts (15 Läufe)** und Umstellung auf native Planung zum 31.12.2026 | hoch | README: Erneuerung alle 14 Tage mit Kalendererinnerung und fester Verantwortlichkeit. Im Januar 2027 neu prüfen, ob die native Planung das Limit aufhebt. |
| R2 | Scheduled Prompt kann eventuell nicht direkt den eigenen Agenten aufrufen, oder die Websuche ist im geplanten Lauf eingeschränkt | hoch | README Schritt 0: vor dem Bau im Tenant testen. Fallback: Scheduled Prompt in Copilot Chat mit dem Agenten per @-Erwähnung. |
| R3 | Bing-Indexierung verzögert, Statusseiten nicht durchsuchbar → Vorfälle erscheinen 1 Tag später oder gar nicht | mittel | Hinnehmen. Transparenz im Fuß („unvollständig per Design“). UPDATE-Logik fängt Nachzügler. |
| R4 | Kein Gedächtnis → Wiederholungen über Tage | mittel | Zeitfenster auf das Veröffentlichungsdatum + UPDATE-Regel. Restduplikate akzeptiert. |
| R5 | Nicht-Determinismus: zwei Läufe liefern unterschiedliche Digests | mittel | Festes Gerüst, Suchmuster aus quellen.txt, Few-Shot-Beispiel. Bei 100 % Reproduzierbarkeit hilft nur die Exit-Option. |
| R6 | Halluzinierte oder falsch zugeordnete Links/Daten | mittel | Regel „ohne Link keine Meldung“. Stichproben im Pilot. Hinweis im Fuß. |
| R7 | Ohne Limit wird der Digest an Großstörungstagen sehr lang | niedrig | „Weitere“ und „Beobachten“ einzeilig. Antwortlängengrenze des Chats beachten, bei Bedarf Fortsetzung. |
| R8 | Tenant-Policy deaktiviert Websuche oder optionale verbundene Erfahrungen | Annahme | Schritt 0 im README |
| R9 | Urheberrecht/Paywall | niedrig | Qualitätsregel 5 |
| A1 | Nutzer hat eine M365-Copilot-Lizenz; Agent wird mit dem Team geteilt, Scheduled Prompt läuft pro Person | Annahme | Für Teamverteilung reicht ein Owner, der das Ergebnis weiterleitet (siehe Ausgabe [8]). |
| A2 | Der Agent ist ein Lagebild für Berater, keine Entscheidungsgrundlage für Mandantenmeldungen | Annahme | Disclaimer |

---

## 8. Strategische Einordnung und Exit-Option (nicht Teil von Phase 2)

Wird der Monitor genutzt und soll er später ins Team bzw. in den Kanal skalieren oder als Wissensbasis für Mandantenarbeit dienen (Trendauswertung pro Quartal, „Welche Dienstleister fallen wie oft aus?“), braucht es **Persistenz**. Der logische nächste Schritt wäre dann:
Power Automate (RSS/HTTP, täglich) → SharePoint-Liste als Vorfallsregister (Dedup über Zeit, Historie) → Copilot-Studio-Agent für Klassifikation und Digest → Post in den Teams-Kanal.
Die Bausteine aus Phase 2 (Taxonomie, Quellen, Konfidenzmodell, Digest-Format) sind **1:1 wiederverwendbar**. Deshalb lohnt es sich, sie jetzt sauber zu bauen. Den Agenten selbst bauen wir dann neu.

---

## 9. Lieferumfang Phase 2

```
/ikt-monitor
  PLAN.md
  instructions.md            (≤ 7.500 Zeichen, Zeichenzahl im Kopf dokumentiert)
  /knowledge/quellen.txt
  /knowledge/taxonomie.txt
  /knowledge/digest-vorlage.txt
  /tests/testfaelle.md       (11 Fälle mit verifizierten Fakten, Quellen, Erwartung, Bewertungsraster)
  README.md                  (Schritt 0 Tenant-Prüfung → Agent anlegen → Wissen hochladen → Websuche aktivieren
                              → Testmodus durchlaufen → Scheduled Prompt einrichten → Erneuerungsroutine)
```
`/skills` nur bei Plan B.

**Zur Freigabe:**
1. Drei statt vier Wissensdateien, keine Skills in v1 – einverstanden?
2. Testmodus mit Stichtag als Bestandteil der Instruktionen – einverstanden?
3. Kein Teams-Kanal-Post in v1 (optional über Outlook-Weiterleitung) – einverstanden?
