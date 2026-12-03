# IKT-Lagebild Finanzsektor – Einrichtung in Microsoft 365 Copilot (Agent Builder)

Täglicher Digest (geplant) und Wochendigest (auf Abruf) zu IKT-Vorfällen bei Finanzdienstleistern (DE/EU) und relevanten IKT-Drittdienstleistern. Er wird als Chat-Antwort ausgegeben und über einen geplanten Prompt jeden Morgen um 07:30 Uhr erzeugt, auf Wunsch mit E-Mail-Benachrichtigung.

## Inhalt

| Datei | Zweck |
|---|---|
| `instructions.md` | Agent-Instruktionen: Orchestrierung der Skill-Kette und harte Regeln (ca. 7.050 von 8.000 Zeichen) |
| `skills/ikt-quellen-abrufen/` | **Skill 1:** Abruf aus kuratierten Quellen + freie Suche → Rohliste. Referenz: `quellen.txt` |
| `skills/ikt-vorfaelle-bewerten/` | **Skill 2:** Filter, Dedup, Klassifikation, Schweregrad, Konfidenz → Vorfallsliste. Referenz: `bewertungsraster.txt` |
| `skills/ikt-digest-erstellen/` | **Skill 3 (Tag):** Tagesdigest im festen Format. Referenz: `digest-vorlage.txt` |
| `skills/ikt-wochendigest-erstellen/` | **Skill 3 (Woche):** Wochendigest mit Verlauf, Mustern, Gesamtübersicht, Gesprächsanlässen. Referenz: `wochen-vorlage.txt` |
| `dist/*.zip` | Upload-fertige Skill-Pakete |
| `pack_skills.py` | Baut die ZIPs nach Änderungen neu |
| `tests/testfaelle.md` | 12 Testfälle + Live-Phase |
| `PLAN.md` | Architektur und Entscheidungen |

Die Wissensdateien liegen **in den Skills** (`references/`) und nicht als separater Upload. Grund: In der aktuellen Preview lassen sich Skills und hochgeladene Wissensdateien laut Berichten nicht im selben Agenten kombinieren. So bleibt jede Datei bei dem Skill, der sie braucht.

---

## Schritt 0 – Voraussetzungen (einmalig, ggf. mit IT)

1. Microsoft-365-Copilot-Lizenz.
2. **Skills im Agent Builder sind Preview** und erfordern die Teilnahme des Tenants am Microsoft **Frontier-Programm**. Fehlt im Agent Builder der Bereich „Skills“, muss die IT das freischalten (Microsoft 365 Admin Center → Copilot → Frontier).
3. **Websuche für Agenten** ist im Tenant erlaubt (Admin: Copilot-Einstellungen → Websuche). Optionale verbundene Erfahrungen dürfen nicht deaktiviert sein, sonst stehen geplante Prompts nicht zur Verfügung.

## Schritt 1 – Agent anlegen

1. Copilot öffnen (`m365.cloud.microsoft/chat` oder Copilot-App) → **Agents** → **Create agent** → Registerkarte **Configure**.
2. **Name:** `IKT-Lagebild FS` (max. 30 Zeichen)
3. **Description:**
   `Tägliches Lagebild zu IKT-Vorfällen, Ausfällen und Cyberangriffen bei Finanzdienstleistern in DE/EU und ihren IKT-Drittdienstleistern – mit Konfidenz- und Schweregradbewertung. Nur öffentliche Quellen, intern für zeb-Berater.`
4. **Instructions:** gesamten Inhalt von `instructions.md` einfügen.

## Schritt 2 – Wissen und Websuche

1. Unter **Knowledge** die **Websuche** einschalten („Search all websites“ bzw. „Web search“).
2. **Keine** Dateien hochladen (siehe oben).
3. **Keine** einzelnen Website-URLs eintragen. Je nach Version schränken eingetragene URLs die Suche auf diese Seiten ein. Die Quellensteuerung läuft über `quellen.txt` im Skill 1.

## Schritt 3 – Skills hochladen

1. Unter **Skills** → **Add skill** → nacheinander hochladen:
   - `dist/ikt-quellen-abrufen.zip`
   - `dist/ikt-vorfaelle-bewerten.zip`
   - `dist/ikt-digest-erstellen.zip`
   - `dist/ikt-wochendigest-erstellen.zip`
2. Prüfen, dass alle vier mit Namen und Beschreibung erscheinen.
3. Lehnt der Upload ein Paket ab, mit `SKILL.md` direkt im ZIP-Wurzelverzeichnis versuchen (ohne Unterordner). Dazu den Skill-Ordner öffnen, Inhalt markieren und als ZIP komprimieren.

## Schritt 4 – Starter-Prompts (optional, erleichtert Tests)

- `Tagesdigest`
- `Tagesdigest Debug: an`
- `Tagesdigest Stichtag: 28.02.2025 Debug: an`
- `Wochendigest`
- `Wochendigest KW 49`

Danach **Create** bzw. **Update** wählen.

## Schritt 5 – Testen

1. Im Agenten `Tagesdigest Debug: an` senden. Prüfen:
   - Wurden alle drei Skills aufgerufen? Rohliste und Vorfallsliste sind im Debug sichtbar.
   - Haben die Links Ziele, und stimmen die Daten?
2. Die Testfälle aus `tests/testfaelle.md` durchlaufen, zuerst die harten Fälle T1, T4, T5, T10, T11, T12.
3. Ergebnisse in der Tabelle der Live-Phase dokumentieren.

## Schritt 6 – Geplanten Prompt einrichten (täglich 07:30)

1. Im Chat **mit dem Agenten** den Prompt `Tagesdigest` senden.
2. Auf den gesendeten Prompt zeigen → **Schedule this prompt** bzw. **Prompt planen**.
3. Wiederholung **täglich**, Uhrzeit **07:30**, **E-Mail-Benachrichtigung** einschalten.
4. Speichern. Verwaltung unter Copilot → geplante Prompts bzw. Tasks → Scheduled.
5. Am Folgetag prüfen, ob Lauf und Mail angekommen sind.

Zeigt der Planungsdialog eine Höchstzahl an Läufen oder ein Enddatum, Erinnerung zur Verlängerung setzen.

## Schritt 7 – Teilen

- Agent über **Share** für Kollegen freigeben. Jeder kann sich einen eigenen geplanten Prompt anlegen (Schritt 6).

## Wochendigest (auf Abruf)

| Prompt | Zeitraum |
|---|---|
| `Wochendigest` | letzte 7 Tage bis jetzt |
| `Wochendigest KW 49` | Kalenderwoche 49 (Mo–So) |
| `Wochendigest Zeitfenster: 30.11.2026 – 03.12.2026` | frei wählbar |

Der Wochendigest recherchiert neu über den gesamten Zeitraum. Er liest die Tagesdigests **nicht**, weil der Agent kein Gedächtnis hat. Abweichungen zu den Tagesdigests sind daher möglich. Meist ist der Wochendigest vollständiger, weil Meldungen inzwischen indexiert sind. Wer ihn regelmäßig will, legt einen zweiten geplanten Prompt an, z. B. montags 08:00 mit `Wochendigest` (Zeitraum dann Mo–Mo).

## Pflege

| Änderung | Vorgehen |
|---|---|
| Quelle ergänzen oder ändern | `skills/ikt-quellen-abrufen/references/quellen.txt` bearbeiten → `python pack_skills.py` → Skill im Agenten ersetzen |
| Bewertungslogik anpassen | `bewertungsraster.txt` bearbeiten → neu packen → ersetzen |
| Digest-Format ändern | `digest-vorlage.txt` und ggf. Aufbau in `ikt-digest-erstellen/SKILL.md` → neu packen → ersetzen |
| Harte Regel ändern | `instructions.md` → in Configure einfügen (Limit 8.000 Zeichen) |

Ohne Python: Skill-Ordner per Rechtsklick → „Komprimieren“ bzw. „Senden an → ZIP-komprimierter Ordner“. Der ZIP-Name muss dem Ordnernamen entsprechen.

## Bekannte Grenzen

- Der Agent sucht über die Websuche. Statusseiten mit JavaScript und Echtzeitdaten sind oft nicht oder nur verzögert auffindbar. Vorfälle können daher einen Tag später erscheinen.
- Kein Gedächtnis zwischen Läufen: Nachmeldungen erscheinen als „UPDATE“, einzelne Wiederholungen sind möglich.
- Skills sind Preview; Limits und Verhalten können sich ändern (Stand 12/2026: max. 8 Skills pro Agent, SKILL.md < 20.000 Zeichen).
- Schweregrad ist indikativ und keine DORA-Klassifikation.
