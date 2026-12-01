# Power-BI-Bericht „SpesenSnap – Spesenauswertung“

![Power-BI-Bericht](../docs/screenshots/powerbi.png)

Ein Berichtsblatt mit vier Kennzahlen, Ausgaben nach Kategorie, nach Belegmonat und nach Händler sowie einer Belegliste. Gespeichert als **Power-BI-Projekt (.pbip)**: Datenmodell in TMDL, Bericht im PBIR-Format. So sind Measures und Visuals als Text in Git lesbar und vergleichbar.

## Aufbau

| Ordner/Datei | Inhalt |
|---|---|
| `SpesenSnap.pbip` | in Power BI Desktop öffnen |
| `SpesenSnap.SemanticModel/definition/tables/` | Tabellen Belege, Kategorien, Verlauf mit Power-Query-Abfragen und DAX-Measures |
| `SpesenSnap.SemanticModel/definition/expressions.tmdl` | Parameter `DatenOrdner`: Pfad zu den CSV-Dateien |
| `SpesenSnap.Report/definition/pages/.../visuals/` | ein JSON pro Visual |
| `data/` | Export aus Dataverse vom 01.12.2026 (Testdaten, E-Mail-Adressen durch Namen ersetzt) |
| `../scripts/powerbi_generator.py` | Skript, das CSVs, Tabellen und Visuals erzeugt hat |

## Measures

| Measure | DAX (gekürzt) | Wert 01.12.2026 |
|---|---|---|
| Genehmigte Ausgaben | `SUM(Bruttobetrag)` bei Status Genehmigt oder Ausgezahlt | 1.004,21 € |
| Offene Freigaben | Anzahl Status Eingereicht | 1 |
| Ø Durchlaufzeit (Std.) | Mittel von (Entschieden am − Eingereicht am) × 24 | 16,4 (8 Belege) |
| Ablehnungsquote | Abgelehnt ÷ alle entschiedenen | 13 % (1 von 8) |
| KI-Erkennungsquote | Erkannt ÷ Belege mit KI-Lauf oder Handeingabe | im Modell, nicht auf dem Blatt |

Alle vier angezeigten Werte habe ich in Python direkt aus `data/belege.csv` nachgerechnet; sie stimmen.

## Öffnen

1. Repository klonen, `powerbi/SpesenSnap.pbip` in Power BI Desktop öffnen.
2. Transformieren → Parameter bearbeiten → `DatenOrdner` auf den eigenen Pfad zu `powerbi/data/` setzen (mit abschließendem `\`).
3. Aktualisieren.

## Warum CSV statt direkter Dataverse-Verbindung

Power BI Desktop braucht für den Dataverse-Connector eine Microsoft-Anmeldung. Mit dem Uni-Konto klappte die Anmeldung in Power BI Desktop nicht. Deshalb liest der Bericht einen Export aus der Dataverse-Web-API (CSV). Produktiv würde man die drei Abfragen auf `CommonDataService.Database("<org>.crm4.dynamics.com")` umstellen und den Bericht im Power-BI-Dienst planmäßig aktualisieren. Die Measures bleiben dabei gleich.

## Was der Bericht über die Daten zeigt

- **SP-01007 (IKEA, 511,67 €)** steht in der Kategorie *Bewirtung* und hat das Belegdatum 04.10.2025. Beides ist beim Handytest so übernommen worden. Kategorie und Datum hätte jemand prüfen müssen.
- **SP-01011** hat das Belegdatum 12.10.2023. Die Richtlinie erstattet Belege über 90 Tage nur mit Begründung. Eine Warnung in der App fehlt noch (siehe Roadmap).
- Die Monatsachse nutzt das **Belegdatum**. Deshalb erscheinen 2023-10 und 2025-10 als eigene Balken. Das ist gewollt: Solche Ausreißer sollen auffallen.
