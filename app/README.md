# SpesenSnap – App-Code (Phase 3–6)

**Stand 29.11.2026:** Die App ist in der Umgebung „SpesenSnap Dev“ (Lösung SpesenSnap) bereits angelegt. Die Screens wurden per Generator direkt in die App-Datei geschrieben und als Lösung importiert. Die App-Prüfung meldet 0 Formelfehler. Die Einfüge-Anleitung unten ist nur noch der Weg für einen Neuaufbau von Hand.

Wichtig: Die Statusspalte heißt in Dataverse **„Belegstatus“**. „Status“ kollidiert im deutschen Dataverse mit der Systemspalte statecode.

Sieben Screens als Power-Apps-Quellcode (pa.yaml, Schema v3.0, gegen das offizielle Microsoft-Schema geprüft: 89 Steuerelemente, 0 Fehler).

| Datei | Screen | Zweck |
|---|---|---|
| scrStart.pa.yaml | Start | Begrüßung, 3 Kennzahlen, Navigation je nach Rolle |
| scrErfassen.pa.yaml | Beleg fotografieren | Foto aufnehmen, Entwurf anlegen |
| scrPruefen.pa.yaml | Prüfen und einreichen | Felder prüfen/ergänzen, einreichen, Entwurf, verwerfen |
| scrMeineBelege.pa.yaml | Meine Belege | Liste mit Suche und Statusfilter |
| scrDetail.pa.yaml | Belegdetail | Foto, Felder, Verlauf, Kommentar, überarbeiten |
| scrFreigaben.pa.yaml | Freigaben | offene Belege für Genehmiger (nur Genehmiger/Admin) |
| scrBuchhaltung.pa.yaml | Buchhaltung | genehmigte Belege im Zeitraum, als ausgezahlt markieren |

## Einfügen in Power Apps Studio (ca. 15 Minuten)

1. **App anlegen:** make.powerapps.com → Umgebung „SpesenSnap Dev“ → Lösungen → SpesenSnap → Neu → App → Canvas-App → Name `SpesenSnap`, Format **Telefon**.
2. **Einstellungen** (Zahnrad): Anzeige → Hochformat, „An Bildschirm anpassen“ an, „Seitenverhältnis sperren“ aus. Allgemein → Datenzeilenlimit 2000.
3. **Daten hinzufügen** → Dataverse → `Spesenbelege`, `Spesenkategorien`, `Rollenzuordnungen`.
4. **App.Formulas:** In der Strukturansicht „App“ wählen → Eigenschaft `Formulas` → Inhalt von `App.Formulas.txt` einfügen.
5. **Screens einfügen:** Je Datei den kompletten Inhalt kopieren → in der Strukturansicht Rechtsklick auf eine freie Stelle → **Einfügen** (Strg+V). Reihenfolge: scrStart zuerst, dann die übrigen. Den leeren Standard-Screen „Screen1“ danach löschen.
6. **Kamera/Foto auf scrErfassen:** Einfügen → Medien → **Bild hinzufügen**. Das Steuerelement heißt dann `AddMediaButton1` / `UploadedImage1` (so erwartet es die Formel). Größe etwa X 40, Y 120, Breite Parent.Width-80, Höhe 520.
7. **Startbildschirm:** App → Eigenschaft `StartScreen` = `scrStart`.
8. **Speichern und testen:** F5 im Browser, danach in der Power-Apps-App am Handy.

## Wenn etwas rot unterstrichen ist

- *Spaltenname unbekannt:* Datenquelle einmal aktualisieren (Daten → … → Aktualisieren).
- *`'Status (Spesenbelege)'` unbekannt:* in der Formel den Namen des Auswahlfelds per IntelliSense neu wählen; deutsche Oberflächen benennen Auswahlen gelegentlich anders.
- *`UploadedImage1` unbekannt:* Das „Bild hinzufügen“-Steuerelement aus Schritt 6 fehlt oder wurde anders benannt.

## Ergänzungen Phase 6 (29.11.2026)

- **scrPruefen / btnEinreichen:** Doppelbeleg-Prüfung über `With({dup: LookUp(…)})`, Warnung beim ersten Tippen (`locDupOk`).
- **scrStart / lblUeberfaellig:** roter Hinweis für Genehmiger, wenn Freigaben länger als 3 Tage warten.
- **scrFreigaben / lblFrInfo:** zeigt „· erinnert TT.MM.“ aus der Spalte „Letzte Erinnerung“.
- **scrBuchhaltung:** „CSV kopieren“ plus Rückfall-Panel (recCsvPanel, lblCsvHinweis, txtCsv, btnCsvSchliessen), falls die Zwischenablage gesperrt ist.
- **Galerien:** Jedes Element in galBelege, galFreigaben und galBuch navigiert direkt mit `Set(gblBeleg, ThisItem); Navigate(scrDetail, …)`.
