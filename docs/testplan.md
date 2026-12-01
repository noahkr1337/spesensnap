# Testplan und Ergebnisse

Alle Tests mit fiktiven Testdaten in der Umgebung „SpesenSnap Dev“. ✅ = bestanden, ⏳ = offen.

## App (Canvas)

| Nr. | Test | Erwartung | Datum | Ergebnis |
|---|---|---|---|---|
| A1 | App-Prüfung (App-Checker) | 0 Formelfehler | 29.11.2026 | ✅ 0 Fehler. 14 Hinweise (Barrierefreiheit, 1× Leistung) am 30.11. behoben, siehe unten |
| A2 | Start: Kennzahlen Entwürfe/Eingereicht/Genehmigt | Zahlen = eigene Belege | 29.11.2026 | ✅ |
| A3 | Pflichtfelder fehlen / Betrag ≤ 0 / Datum in der Zukunft | Fehlermeldung, kein Einreichen | 29.11.2026 | ✅ |
| A4 | Doppelbeleg (SP-01006 = Kopie von SP-01001) | Warnung mit Belegnummer, Einreichen erst beim zweiten Tippen | 29.11.2026 | ✅ |
| A5 | Listen „Meine Belege“, „Freigaben“, „Buchhaltung“ antippen | Detailansicht öffnet | 29.11.2026 | ✅ (nach Korrektur) |
| A6 | CSV kopieren (Buchhaltung) | CSV mit 3 genehmigten Belegen; Textfeld als Rückfall | 29.11.2026 | ✅ |
| A7 | Auswertung November gegen Dataverse | 84,49 € · 1 wartend · Ø 6,45 Std. · 25 % | 30.11.2026 | ✅ (nach Korrektur der Prozentformel) |
| A8 | Handytest: Foto → KI → prüfen → einreichen | Beleg eingereicht, KI-Status „Erkannt“, Genehmiger gesetzt | 29.11.2026 | ✅ SP-01007. Gefunden: MwSt 7.564 statt 75,64 → Zahlenformat korrigiert (30.11.) |
| A9 | Stoppuhr: Erfassung mit KI | Zeit vom Foto bis zum vorausgefüllten Formular | 01.12.2026 | ✅ 7–12 s, echte Bons per Kamera und eingefügte Testbelege etwa gleich schnell |
| A10 | Stoppuhr: Erfassung von Hand (Vergleich) | Zeitersparnis gegenüber A9 | 01.12.2026 | ✅ gemessen: 8,2 / 10,0 / 11,4 / 7,5 s, Ø 9,3 s. **Kein messbarer Zeitvorteil** der KI (A9: 7–12 s) |

## Flows

| Nr. | Test | Erwartung | Datum | Ergebnis |
|---|---|---|---|---|
| F1 | Einreichen (SP-01002) | Genehmigung startet, Genehmiger gesetzt | 29.11.2026 | ✅ |
| F2 | Genehmigen | Status Genehmigt, Entschieden am/von, Kommentar | 29.11.2026 | ✅ |
| F3 | Ablehnen mit Kommentar (SP-01003) | Status Abgelehnt, Kommentar sichtbar | 29.11.2026 | ✅ |
| F4 | Antragsteller ohne Rolle (SP-01005) | Standardgenehmiger aus Umgebungsvariable | 29.11.2026 | ✅ |
| F5 | Abgelehnten Beleg erneut einreichen | neue Genehmigung | 29.11.2026 | ✅ |
| F6 | Fehler im Freigabe-Flow (Catch): Standardgenehmiger kurz auf ungültige Adresse, Testbeleg SP-01008 ohne Rolle eingereicht | Beleg zurück auf Entwurf mit Hinweis | 30.11.2026 | ✅ Status Entwurf, Kommentar „Die Freigabe konnte nicht abgeschlossen werden … Bitte erneut einreichen.“ Danach Standardgenehmiger wiederhergestellt |
| F7 | Erinnerung (täglich 08:00) | Belege > 3 Tage bekommen „Letzte Erinnerung“ | 29./30.11.2026 | ✅ manuell und planmäßig (30.11., 08:00) |
| F8 | Verlauf: neuer Beleg (Testbeleg SP-01012, danach gelöscht) | Eintrag „Entwurf“ mit Antragsteller | 01.12.2026 | ✅ |
| F9 | Verlauf: Buchhaltung setzt SP-01000 auf Ausgezahlt | Eintrag „Ausgezahlt · Buchhaltung“ | 01.12.2026 | ✅ |
| F10 | Verlauf: Erinnerung an SP-01001 vermerkt | Eintrag „Erinnerung“ mit Genehmiger | 01.12.2026 | ✅ |
| F11 | Verlauf nachgetragen für alle Altbelege (aus Erstellt/Eingereicht/Entschieden am) | 32 Einträge, Reihenfolge plausibel | 01.12.2026 | ✅ |

## Ausbau (Phase 10)

| Nr. | Test | Erwartung | Datum | Ergebnis |
|---|---|---|---|---|
| X1 | Detailansicht zeigt Zeitleiste aus Belegverlauf | Einträge sortiert nach Zeitpunkt, Kommentar bei Ablehnung | 01.12.2026 | Formel ohne Fehler, App veröffentlicht; Sichtprüfung am Handy ⏳ |
| X3 | Power-BI-Bericht: 4 Kennzahlen gegen Nachrechnung aus belege.csv | 1.004,21 € · 1 · 16,4 Std. · 13 % | 01.12.2026 | ✅ alle vier stimmen |
| X2 | DATEV-Export November (3 Belege) | Header EXTF/700/21, Konten 4930/4650/4660, BU 9/8/leer | 01.12.2026 | ✅ nachgerechnet, siehe [docs/datev/](datev/); Klick in der App ✅ (Noah, 01.12.) |

## KI-Belegerkennung

| Nr. | Test | Ergebnis |
|---|---|---|
| K1 | 15 Testbelege (am Rechner erzeugt) | Händler 15/15, Datum 14/15, Betrag 14/15, MwSt 11/15, Ø 4,7 s |
| K2 | 6 fotorealistische Bons (Gemini) | Datum 6/6, Betrag 6/6, MwSt 5/6, Händler 6/6 Firmenname (4× GmbH statt Ladenname), Ø 5,5 s |

Details: [ki/README.md](../ki/README.md)

## Agent (Copilot Studio)

12 von 12 Testfällen bestanden, darunter exakte Summen (T1 76,49 €, T3 466,49 €) und die Sicherheitstests T8 (fremde Belege) und T9 (Injektion). Details: [agent/README.md](../agent/README.md)

## Prüfwerkzeuge

- **App-Checker** (aus der exportierten App gelesen): 0 Fehler. Hinweise vom 30.11.:
  - 8× TabIndex fehlt bei Zurück-Pfeilen und Galerien → `TabIndex = 0`
  - 4× AccessibleLabel fehlt (3 Galerien, Foto-Knopf) → Labels ergänzt
  - 1× `CountRows(galBuch.AllItems)` → Summe und Anzahl direkt aus der gefilterten Datenquelle
- **Delegation:** Listen filtern delegierbar in Dataverse (`=`, `>=`, `<=`, Auswahlspalten). Nicht delegierbar ist nur die Auswertung (`GroupBy` in einer Collection, Datenzeilenlimit 2000); das ist im Screen vermerkt. Für große Datenmengen wäre Power BI der richtige Weg.
