# KI-Belegerkennung (Phase 5)

**Modell:** AI Builder, vorgefertigtes Belegmodell („Receipt Scanning Model“, in Power Apps als Datenquelle „Belegverarbeitung“).
**Einbau:** Der Knopf „Weiter“ auf scrErfassen legt den Entwurf an und ruft dann `Belegverarbeitung.Predict(UploadedImage1.Image)` auf. Händler, Datum, Bruttobetrag und MwSt werden vorbefüllt, KI-Status = Erkannt. Schlägt der Aufruf fehl, wird der KI-Status auf „Fehlgeschlagen“ gesetzt, und der Nutzer gibt die Werte von Hand ein. Die KI entscheidet nichts allein: Jeder Wert wird auf scrPruefen geprüft und bestätigt.

## Messung (29.11.2026, 15 fiktive Testbelege, je ein Aufruf über die Dataverse-Aktion `Predict`)

| Feld | richtig | Quote |
|---|---|---|
| Händler | 15 von 15 | 100 % |
| Datum | 14 von 15 | 93 % |
| Bruttobetrag | 14 von 15 | 93 % |
| MwSt | 11 von 15 | 73 % |

Ø Antwortzeit des Modells: 4,7 s pro Beleg (reine Modellzeit). Kosten laut Antwort: 8 Copilot Credits pro Beleg, 0 AI-Builder-Credits.

**Fehlerbilder:**
- SSN-04: A4-Hotelrechnung mit zwei Steuersätzen – kein Datum, keine MwSt.
- SSN-15: handschriftliches Trinkgeld als eigenes Feld; Bon-Summe 37,50 statt 41,00 inkl. Trinkgeld.
- MwSt fehlt bei dunklem Foto (SSN-05), CHF-Beleg (SSN-12) und altem, zerknittertem Bon (SSN-13).
- Eine Währung liefert das Modell nicht; der CHF-Beleg muss von Hand umgestellt werden.

**Einschränkungen:** Die Testbelege sind am Rechner erzeugte Bilder, keine Handyfotos. Echte Fotos dürften schlechter abschneiden; vor dem CV mit einigen echten Fotos gegenprüfen. Power Apps meldet beim Einbinden des Modells, dass in der Umgebung kein Guthaben für Copilot Credits bzw. AI Builder eingetragen ist. Die Aufrufe liefen am 29.11. trotzdem; fällt die KI aus, greift die Handeingabe.

Rohdaten: `ki_ergebnisse_2026-11-29.json` (Beleg-ID, Händler, Datum, Betrag, MwSt, Antwortzeit in ms).

## Zweiter Lauf: 6 fotorealistische Bons (KI-generiert, 29.11.2026)

Belege und Soll-Werte: `sample-receipts/realistisch/`. Die Bilder sind fotorealistisch mit echten Untergründen, Licht, Perspektive und Knicken, aber **nicht fotografiert**, sondern mit Google Gemini erzeugt.

| Feld | richtig |
|---|---|
| Datum | 6 von 6 |
| Bruttobetrag | 6 von 6 |
| MwSt | 5 von 6 (Tankstelle mit zwei Steuersätzen: keine MwSt) |
| Händler | 6 von 6 ein Firmenname vom Bon; 2 von 6 der Ladenname, 4 von 6 die GmbH dahinter (z. B. „Schuhmoden Müller GmbH“ statt „Schuh-Welt City-Galerie“) |

Ø Antwortzeit 5,5 s. **Folgerung:** Betrag und Datum sind verlässlich. Beim Händler muss der Nutzer gelegentlich auf den Ladennamen korrigieren. Belege mit mehreren Steuersätzen brauchen eine manuelle MwSt. Der Casino-Beleg (Chips-Kauf) wurde technisch korrekt gelesen, ist aber fachlich nicht erstattungsfähig. Ein Fall für eine Kategorie- oder Richtlinienprüfung (Ausbaustufe).
