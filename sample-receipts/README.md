# Testbelege (fiktiv)

15 erfundene Kassenbons und Rechnungen zum Testen der KI-Belegerkennung. Alle Firmen, Adressen und Nummern sind erfunden; jeder Beleg trägt den Hinweis „MUSTERBELEG – fiktiv“.

Die Soll-Werte stehen in `soll_werte.csv` (Händler, Belegdatum, Brutto inkl. ggf. Trinkgeld, MwSt, Währung, Kategorie, Qualität, Testzweck).

| Qualität | Belege |
| --- | --- |
| sauber | 01, 09, 15 |
| schief | 02, 12, 14 |
| kleine Schrift | 03 |
| A4-Rechnung | 04, 08, 11 |
| dunkel | 05, 06 |
| zerknittert | 07, 13 |
| langer Bon | 10 |

Sonderfälle für Geschäftsregeln: 14 ist ein Doppelbeleg zu 02, 13 ist älter als 90 Tage, 12 ist in CHF und über 500, 15 hat ein handschriftliches Trinkgeld, 04 hat zwei MwSt-Sätze.
