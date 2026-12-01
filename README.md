# SpesenSnap

Mobile Spesen-App mit KI-Belegerkennung, Freigabe-Workflow und Chat-Assistent, gebaut mit **Power Apps, Dataverse, Power Automate, AI Builder und Copilot Studio**.

> 🎬 Demo-Video (2 Min.): [youtu.be/_A3UUR_Rngw](https://youtu.be/_A3UUR_Rngw) · Alle Firmen, Personen und Belege in diesem Repository sind erfunden.

## Problem

Spesenabrechnung kostet Zeit: Zettel sammeln, Beträge abtippen, der Freigabe hinterherlaufen. Führungskräfte genehmigen per E-Mail-Pingpong, und die Buchhaltung tippt am Ende alles noch einmal ab.

## Lösung

- **Foto statt Abtippen:** Beleg fotografieren, die KI schlägt Händler, Datum, Betrag und MwSt vor, der Mensch prüft und reicht ein.
- **Freigabe per Klick:** Beim Einreichen startet automatisch eine Genehmigung beim zuständigen Genehmiger (Fallback-Genehmiger, wenn keiner hinterlegt ist). Entscheidung und Kommentar landen im Beleg.
- **Kein Hinterherlaufen:** Wartet ein Beleg länger als 3 Tage, wird der Genehmiger täglich erinnert.
- **Doppelbelege:** Gleicher Händler, gleiches Datum, gleicher Betrag → Warnung vor dem Einreichen.
- **Buchhaltung:** genehmigte Belege im Zeitraum, „Ausgezahlt“ markieren, CSV für Excel und ein **DATEV-Export** (Buchungsstapel mit SKR03-Konten und Steuerschlüssel) · [docs/datev/](docs/datev/)
- **Nachvollziehbar:** Jede Statusänderung und jede Erinnerung landet im **Belegverlauf**; die Detailansicht zeigt ihn als Zeitleiste (wer, wann, mit welchem Kommentar).
- **Auswertung:** Summe, offene Freigaben, Ø Freigabedauer, Ablehnungsquote, Ausgaben nach Kategorie, in der App und zusätzlich als **Power-BI-Bericht** (Kategorie, Monat, Top-Händler) · [powerbi/](powerbi/)
- **Chat-Assistent:** beantwortet „Wie viel habe ich im November abgerechnet?“ exakt aus der Datenbank, kennt die Spesenrichtlinie und vermerkt nach Rückfrage eine Erinnerung.

## Architektur

![Architektur](docs/architektur.png)

| Baustein | Aufgabe |
|---|---|
| Canvas-App (8 Screens) | Foto, Prüfen, Meine Belege, Detail, Freigaben, Buchhaltung, Auswertung · Code: [app/](app/) |
| AI Builder | vorgefertigtes Belegmodell, direkt aus der App aufgerufen (`Predict`); fällt es aus, gibt man die Werte von Hand ein · [ki/](ki/) |
| Dataverse | Spesenbeleg, Belegverlauf, Spesenkategorie, Rollenzuordnung |
| Flow „SSN Freigabe starten“ | Dataverse-Trigger, Genehmigung, Entscheidung zurückschreiben, Try/Catch · [flows/](flows/) |
| Flow „SSN Erinnerung“ | täglich 08:00, Belege > 3 Tage offen |
| Flows „SSN Verlauf protokollieren“ / „SSN Verlauf Erinnerung“ | schreiben bei jeder Statusänderung bzw. Erinnerung einen Eintrag in den Belegverlauf |
| Copilot-Studio-Agent | 4 Agent-Flows + Spesenrichtlinie · [agent/](agent/) |
| Power BI Desktop | Bericht als Power-BI-Projekt (TMDL + PBIR), Daten per Dataverse-Export · [powerbi/](powerbi/) |

## Datenmodell

| Tabelle | Wichtige Spalten |
|---|---|
| Spesenbeleg (`ssn_spesenbeleg`) | Belegnummer (Autonummer SP-xxxxx), Händler, Belegdatum (nur Datum), Bruttobetrag, MwSt-Betrag, Währung, Kategorie (Lookup), Zahlungsart, Anlass, Beleg-Foto, Belegstatus (Entwurf → Eingereicht → Genehmigt/Abgelehnt → Ausgezahlt), KI-Status, Antragsteller/Genehmiger (E-Mail), Eingereicht am, Entschieden am/von, Kommentar, Letzte Erinnerung |
| Belegverlauf (`ssn_belegverlauf`) | Beleg (Lookup, kaskadierendes Löschen), Status, Zeitpunkt, Akteur, Kommentar |
| Spesenkategorie (`ssn_kategorie`) | Name, Aktiv, Sachkonto (SKR03, für den DATEV-Export) |
| Rollenzuordnung (`ssn_rollenzuordnung`) | E-Mail (Primärspalte), Anzeigename, Rolle (Mitarbeiter, Genehmiger, Buchhaltung, Admin), Genehmiger (E-Mail), Aktiv |

Status-Ablauf und Geschäftsregeln: [docs/konzept.md](docs/konzept.md)

## Screenshots

| Start | Beleg erfassen | Meine Belege | Auswertung |
|---|---|---|---|
| ![Start](docs/screenshots/start.png) | ![Erfassen](docs/screenshots/erfassen.png) | ![Meine Belege](docs/screenshots/meine_belege.png) | ![Auswertung](docs/screenshots/auswertung.png) |

Chat-Assistent: ![Agent](docs/screenshots/agent/T01_ausgaben_november.jpg)

Power-BI-Bericht: ![Power BI](docs/screenshots/powerbi.png)

## Ergebnisse (gemessen, nicht geschätzt)

| Was | Ergebnis |
|---|---|
| KI-Erkennung, 15 erzeugte Testbelege | Händler 15/15, Datum 14/15, Betrag 14/15, MwSt 11/15, Ø 4,7 s |
| KI-Erkennung, 6 fotorealistische Bons | Datum 6/6, Betrag 6/6, MwSt 5/6, Ø 5,5 s |
| Erfassungszeit mit KI (Stoppuhr) | 7–12 s vom Foto (Kamera oder eingefügtes Bild) bis zum vorausgefüllten Formular, echte Bons und erzeugte Testbelege etwa gleich schnell |
| Handytest (echtes Foto) | eingereicht, KI-Status „Erkannt“, Genehmigung gestartet; dabei Zahlenformat-Fehler bei der MwSt gefunden und behoben |
| Freigabe-Flow | 6/6 Tests (Genehmigen, Ablehnen mit Kommentar, Fallback-Genehmiger, erneut einreichen, Fehlerpfad) |
| Auswertung | 4/4 Kennzahlen stimmen mit direkter Dataverse-Abfrage überein |
| Chat-Assistent | 12/12 Testfälle, darunter exakte Summen und zwei Sicherheitstests |
| App-Checker | 0 Fehler; 14 Hinweise (Barrierefreiheit, Leistung) behoben |

Vollständiger Testplan: [docs/testplan.md](docs/testplan.md) · Ein Stoppuhr-Vergleich mit reiner Handeingabe steht noch aus.

## Sicherheit und Datenschutz

Kurz: Rollen in der App sind Komfort, echte Zugriffskontrolle bräuchte Dataverse-Sicherheitsrollen. Der Agent filtert jede Abfrage hart auf die Nutzer-E-Mail und maskiert Eingaben; mangels Lizenz läuft er im Test mit einem fest konfigurierten Demo-Nutzer statt mit Microsoft-Anmeldung. Ehrliche Einordnung mit Lücken und nächsten Schritten: [docs/sicherheit.md](docs/sicherheit.md)

## Setup

1. Umgebung mit Dataverse, z. B. [Power Apps Developer Plan](https://learn.microsoft.com/power-platform/developer/plan).
2. Lösung importieren: [solution/](solution/) (ZIP, nicht verwaltet; Anleitung dort).
3. Verbindungen herstellen (Dataverse, Genehmigungen), Umgebungsvariablen `ssn_StandardGenehmiger` und `ssn_AgentDemoNutzer` setzen.
4. Testdaten: Kategorien und eine Rollenzuordnung anlegen; Testbelege in [sample-receipts/](sample-receipts/).

## Learnings

- **Lizenzen zuerst prüfen.** Mit einem Uni-Konto gehen Developer Plan, Dataverse, Genehmigungen und AI Builder, aber kein Teams/Outlook und kein Copilot-Studio-Agent mit Anmeldung. Das Design musste sich danach richten (Genehmigungscenter statt Teams, Erinnerung in der App statt per Mail, Demo-Nutzer im Agenten).
- **Namen in Dataverse sind tückisch.** Eine eigene Spalte „Status“ kollidiert im deutschen Dataverse mit der Systemspalte; eine eigene Tabelle „Kategorie“ mit der Standardtabelle.
- **Formate sind Fehlerquellen.** `Text(x, "0%")` rechnet nicht in Prozent um; die KI liefert „75.64“, das deutsche Zahlenformat macht daraus 7.564. Beides fiel erst beim Gegenprüfen mit echten Daten auf.
- **Agenten brauchen Leitplanken außerhalb des Modells.** Summen rechnet die Datenbank, die Nutzer-E-Mail kommt aus der Konfiguration, Schreiben nur nach Rückfrage. Optionale Tool-Eingaben lässt das Modell gern weg, deshalb wurden sie Pflichtfelder.

## Roadmap

Dataverse-Sicherheitsrollen · Agent mit Microsoft-Anmeldung und Veröffentlichung in Teams · zweite Freigabe ab 500 € · Warnung bei Belegen älter als 90 Tage · Power BI direkt an Dataverse mit geplanter Aktualisierung · Pipeline Dev → Test → Prod

---
Projekt im Rahmen des Studiums an der Universität Augsburg. Alle Firmen, Personen und Belege sind erfunden.
