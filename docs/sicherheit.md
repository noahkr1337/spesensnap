# Sicherheit und Datenschutz – ehrliche Einordnung

SpesenSnap ist ein Portfolio-Projekt in einer Developer-Umgebung mit fiktiven Daten. Diese Seite trennt, was umgesetzt ist, von dem, was im Echtbetrieb fehlen würde.

## Was umgesetzt ist

| Bereich | Umsetzung |
|---|---|
| Rollen in der App | Tabelle `Rollenzuordnung` (Mitarbeiter, Genehmiger, Buchhaltung, Admin). Die App blendet Screens und Knöpfe danach ein oder aus. |
| Eigene Daten | „Meine Belege“, Kennzahlen und KI-Ergebnisse filtern auf `User().Email`. |
| Freigabe | Entscheidung nur über den Genehmigungsprozess (Power Automate Approvals), nicht per Knopf in der App. Wer entschieden hat und wann, steht im Beleg. |
| Agent | Die Nutzer-E-Mail geht als fester Wert in jeden Flow, nie als KI-gefülltes Feld. Jeder Flow filtert hart auf diese E-Mail. Benutzerwerte werden vor der Abfrage maskiert (OData `'` → `''`, FetchXML XML-Zeichen). Die einzige Schreibaktion fragt vorher nach und prüft im Flow erneut. Tests T8 (fremde Belege) und T9 (Injektion) bestanden. |
| Fehlerfälle | Freigabe-Flow mit Try/Catch: Bei Fehler oder Zeitüberschreitung geht der Beleg mit Hinweis zurück auf „Entwurf“. Agent-Flows antworten bei Fehlern mit einer neutralen Meldung statt mit erfundenen Werten. |
| Konfiguration | Standardgenehmiger und Agent-Demo-Nutzer als Umgebungsvariablen; Verbindungen über Verbindungsreferenzen. Keine Schlüssel oder Kennwörter im Repository. |
| KI | Die Belegerkennung macht nur Vorschläge. Jeder Wert wird vor dem Einreichen von einem Menschen geprüft; der KI-Status („Erkannt“/„Fehlgeschlagen“) wird am Beleg gespeichert. |

## Was im Echtbetrieb fehlt

| Lücke | Warum es wichtig ist | Was man tun würde |
|---|---|---|
| **Keine Dataverse-Sicherheitsrollen** | Die App-Rollen sind Komfort. Wer die Tabelle direkt öffnet (z. B. über make.powerapps.com oder die Web-API), sieht alle Belege. | Eigene Sicherheitsrollen: Mitarbeiter = Benutzer-Ebene (nur eigene Zeilen), Genehmiger = Geschäftsbereich, Buchhaltung = Organisation lesen. |
| **Agent ohne echte Anmeldung** | Mit der Uni-Lizenz ist nur ein Agent-Typ ohne Microsoft-Anmeldung möglich. Der Demo-Nutzer kommt aus einer Umgebungsvariable. | Copilot-Studio-Lizenz, Standard-Agent mit „Mit Microsoft authentifizieren“, `System.User.Email` statt Umgebungsvariable. |
| **Flows mit Ersteller-Verbindung** | Agent-Flows laufen mit den Rechten des Erstellers; der E-Mail-Filter im Flow ist die einzige Sperre. | Endbenutzer-Verbindungen bzw. Ausführung im Kontext des Nutzers, zusätzlich Sicherheitsrollen. |
| **Kein Lösch- und Aufbewahrungskonzept** | Belegfotos sind personenbezogene Daten; steuerlich gelten Aufbewahrungsfristen. | Aufbewahrung nach GoBD (in der Regel 8–10 Jahre für Buchungsbelege), danach automatische Löschung; Auskunfts- und Löschprozess nach DSGVO. |
| **Transparenz über KI** | Nutzer sollen wissen, dass ein Modell Belege liest. | Hinweis in der App und im Datenschutzhinweis; Modellwahl und Region dokumentieren (Daten bleiben in der EU-Region der Umgebung). |
| **Keine Trennung Dev/Test/Prod** | Alles liegt in einer Developer-Umgebung. | Verwaltete Lösung, Pipeline Dev → Test → Prod, Umgebungsvariablen pro Stufe. |
| **Zweite Freigabe ab 500 €** | In der fiktiven Richtlinie verlangt, aber nicht gebaut. | Zweite Genehmigungsstufe im Freigabe-Flow. |

## Datenschutz im Repository

- Alle Belege, Firmen und Personen sind erfunden. Die Testbelege wurden am Rechner erzeugt (Python bzw. Google Gemini).
- Echte E-Mail-Adressen, Umgebungs-URL und IDs sind vor dem Hochladen ersetzt (`genehmiger@beispiel.de`, `<deine-org>`).
- Screenshots sind so zugeschnitten, dass keine echte E-Mail-Adresse zu sehen ist.
