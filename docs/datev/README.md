# DATEV-Export (Buchungsstapel, SKR03)

Der Knopf **„DATEV-Export“** auf dem Screen Buchhaltung erzeugt aus den genehmigten Belegen im gewählten Zeitraum eine Datei im DATEV-Format „Buchungsstapel“. Dieses Format liest DATEV Rechnungswesen beim Import ein. Wie beim einfachen CSV-Export wird der Text in die Zwischenablage kopiert und erscheint zusätzlich in einem Textfeld, aus dem man ihn markieren und kopieren kann. Als `EXTF_….csv` gespeichert, kann die Buchhaltung ihn weitergeben.

Beispiel aus den Testdaten (November 2026): [EXTF_Buchungsstapel_Beispiel_2026-11.csv](EXTF_Buchungsstapel_Beispiel_2026-11.csv)

## Aufbau

| Zeile | Inhalt |
|---|---|
| 1 | Header: `"EXTF";700;21;"Buchungsstapel";13;<Zeitstempel>;;"SS";;;<Beraternr.>;<Mandantennr.>;<WJ-Beginn>;4;<Datum von>;<Datum bis>;"Spesen SpesenSnap";;1;0;0;"EUR"` |
| 2 | Spaltenüberschriften (die ersten 14 Spalten des Buchungsstapels) |
| ab 3 | Eine Buchung je Beleg |

Je Beleg wird eine Buchung erzeugt:

| Feld | Wert |
|---|---|
| Umsatz | Bruttobetrag mit Dezimalkomma, z. B. `19,29` |
| Soll/Haben | `S` (Aufwand im Soll) |
| Konto | Sachkonto der Kategorie (neue Spalte `Sachkonto` in Spesenkategorien) |
| Gegenkonto | `1740` Verbindlichkeiten aus Lohn und Gehalt. Annahme: Die Erstattung läuft laut Spesenrichtlinie über die Gehaltsabrechnung. |
| BU-Schlüssel | `9` bei 19 % Vorsteuer, `8` bei 7 %. Die App erkennt den Satz am Verhältnis MwSt zu Netto. Leer, wenn keine MwSt erfasst ist oder der Satz gemischt ist. |
| Belegdatum | `TTMM` |
| Belegfeld 1 | Belegnummer, z. B. `SP-01002` |
| Buchungstext | Händler, höchstens 60 Zeichen |

## Kontenzuordnung (Demo, SKR03)

| Kategorie | Konto | Bezeichnung |
|---|---|---|
| Reisekosten | 4660 | Reisekosten Arbeitnehmer |
| Bewirtung | 4650 | Bewirtungskosten |
| Büromaterial | 4930 | Bürobedarf |
| Software und Abos | 4964 | Aufwendungen für die zeitlich befristete Überlassung von Rechten (Lizenzen) |
| Fortbildung | 4945 | Fortbildungskosten |
| Sonstiges | 4900 | Sonstige betriebliche Aufwendungen (auch Rückfall ohne Kategorie) |

Die Konten sind in Dataverse gepflegt (Tabelle Spesenkategorien, Spalte Sachkonto). Die Buchhaltung kann sie ändern, ohne die App anzufassen.

## Grenzen (ehrlich)

Das ist ein Portfolio-Prototyp, keine geprüfte DATEV-Schnittstelle. Vor dem echten Einsatz müsste die Steuerberatung Folgendes abstimmen:

- **Nicht gegen einen DATEV-Import getestet.** Ich habe kein DATEV-Konto. Header und Spalten folgen der öffentlichen Formatbeschreibung auf developer.datev.de. Die Datei enthält aber nur die ersten 14 der über 100 Spalten, und die Pflichtfelder im Header sind mit Platzhaltern gefüllt (Beraternummer 1001, Mandantennummer 1).
- **Bewirtung:** Steuerlich gehören 70 % auf 4650 und 30 % auf 4654 (nicht abzugsfähig). Der Export bucht alles auf 4650.
- **Kontenrahmen und Gegenkonto** sind Annahmen (SKR03, 1740). Ein SKR04-Mandant braucht andere Konten.
- **Belege mit gemischten Steuersätzen** (z. B. Supermarkt mit 7 % und 19 %) bekommen keinen BU-Schlüssel. Sie müssten von Hand aufgeteilt werden.
- **Wirtschaftsjahr:** Ein Buchungsstapel darf nur Belege eines Wirtschaftsjahres enthalten. Der Zeitraum sollte deshalb nicht über den Jahreswechsel gehen. In den Testdaten liegt z. B. SP-01011 (Belegdatum 2023, von der KI so gelesen) außerhalb.
- **Kein Beleg-Link:** Die Fotos werden nicht übertragen. DATEV Unternehmen online hätte dafür eine eigene Schnittstelle.
