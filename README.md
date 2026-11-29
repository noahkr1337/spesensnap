# SpesenSnap

Mobile Spesen-App mit KI-Belegerkennung und Freigabe-Workflow – gebaut mit Power Apps, Dataverse, Power Automate, AI Builder und Copilot Studio.

> Status: in Arbeit · Demo-Video: _folgt_ · Alle Daten und Belege in diesem Repository sind fiktiv.

## Problem

Spesenabrechnung kostet Zeit: Belege sammeln, abtippen, der Freigabe hinterherlaufen. Mitarbeitende verlieren Zettel, Führungskräfte genehmigen per E-Mail-Pingpong, die Buchhaltung tippt alles noch einmal ab.

## Lösung

- Beleg fotografieren, die KI schlägt Händler, Datum und Betrag vor, der Mensch prüft und reicht ein
- Freigabe per Klick in Teams oder Outlook, Mitarbeitende werden automatisch informiert
- Buchhaltung sieht genehmigte Belege, markiert sie als ausgezahlt und exportiert sie als CSV
- Dashboard: Ausgaben nach Kategorie
- Chat-Assistent (Copilot Studio) beantwortet Fragen wie „Wie viel habe ich im November für Bewirtung abgerechnet?“

## Architektur

![Architektur](docs/architektur.png)

| Baustein | Aufgabe |
| --- | --- |
| Canvas-App | Foto, Formular, Listen, Freigaben, Buchhaltung, Dashboard |
| Dataverse | Tabellen Spesenbeleg, Kategorie, Rollenzuordnung |
| Flow „Beleg analysieren“ | Foto an AI Builder, erkannte Werte zurück |
| Flow „Freigabe starten“ | Genehmigung in Teams/Outlook, Entscheidung speichern, Mitarbeiter informieren |
| Flows „Erinnerung“, „Export CSV“ | Erinnerung nach 3 Tagen, CSV für die Buchhaltung |
| Copilot-Studio-Agent | Auswertungen, Belegstatus, Richtlinienfragen (Details: [agent/agent-bauplan.md](agent/agent-bauplan.md)) |

## Datenmodell

_Screenshot der Tabellen und Beziehungen folgt (docs/datenmodell.png)._

## Screenshots

_folgen in [screenshots/](screenshots/)_

## Ergebnisse

_Echte Messwerte folgen: Erkennungsquote der KI (n = 15 Testbelege, siehe [sample-receipts/](sample-receipts/)) und Erfassungszeit manuell vs. mit KI._

## Sicherheit und Datenschutz

- Rollen in der App sind Komfort; echte Zugriffskontrolle läuft über Dataverse-Sicherheitsrollen (Roadmap).
- Keine Geheimnisse im Repository; Konfiguration über Umgebungsvariablen.
- Nur fiktive Beispielbelege; im Echtbetrieb wären Aufbewahrungs- und Löschkonzept sowie Transparenz über den KI-Einsatz nötig.

## Setup

1. Power Apps Developer Plan (oder Umgebung mit Dataverse)
2. Lösung aus [solution/](solution/) importieren
3. Verbindungen (Dataverse, Genehmigungen, Outlook/Teams) herstellen, Umgebungsvariable `StandardGenehmiger` setzen

## Learnings und Roadmap

_folgt_

---
Projekt im Rahmen des Studiums an der Universität Augsburg. Alle Firmen, Personen und Belege sind erfunden.
