# Projekt-Log SpesenSnap

Format: Datum · was gebaut · Problem · Lösung · Screenshot

| Datum | Was | Problem | Lösung | Screenshot |
| --- | --- | --- | --- | --- |
| 28.11.2026 | Developer Plan aktiviert (Uni-Konto, Universität Augsburg) | Einrichtung dreimal durchlaufen, drei gleichnamige Developer-Umgebungen | Eine Umgebung als Arbeitsumgebung festgelegt (siehe 29.11.) | – |
| 29.11.2026 | Lizenzlage geklärt | Unklar, ob Copilot Studio veröffentlichen kann | Uni-Lizenz = Office A3 + Copilot Chat (Basic): keine M365-Copilot-/Copilot-Studio-Lizenz → Agent wird gebaut und im Testbereich vorgeführt (Plan A) | – |
| 29.11.2026 | Umgebung in „SpesenSnap Dev“ umbenannt | – | Typ Entwickler, nicht verwaltet, Dataverse ja, Region Europa, URL <deine-org>.crm4.dynamics.com | – |
| 29.11.2026 | 15 fiktive Testbelege + Soll-Werte erstellt | – | sample-receipts/ und Tabelle „Testbelege – Soll-Werte und KI-Messung“ | – |
| 29.11.2026 | Repo-Struktur, Konzept, Architekturbild | – | docs/konzept.md, docs/architektur.png | – |
| 29.11.2026 | Phase 2: Herausgeber „Noah Kranich“ (Präfix ssn, Optionswert-Präfix 10000), Lösung „SpesenSnap“ 1.0.0.0, Tabellen ssn_spesenbeleg (18 Spalten + Lookup), ssn_kategorie, ssn_rollenzuordnung | Standardtabelle „Kategorien“ (categories) existiert schon → Namenskollision in App und Flows | Anzeigename unserer Tabelle: „Spesenkategorie / Spesenkategorien“ (logisch weiter ssn_kategorie) | – |
| 29.11.2026 | Testdaten: 6 Kategorien, Rolleneintrag (Admin, Genehmiger = selbst), 5 Belege SP-01000 bis SP-01004 in allen Status | Autonummer startet bei 01000 | unkritisch | – |
| 29.11.2026 | Smoke-Test (0.3): Sofort-Flow mit Dataverse „Listenzeilen“ + „Starten und auf Genehmigung warten“ | Lizenzanzeige zeigt nur „Power Automate Free“ | Lauf trotzdem erfolgreich, kein Premium-Hinweis → Developer Plan deckt Dataverse ab. Test-Flow gelöscht | – |
| 29.11.2026 | Genehmigung entschieden | Login in Teams und Outlook mit Uni-Konto nicht möglich | Genehmigung im Power-Automate-Genehmigungscenter entschieden (funktioniert). Für Phase 4 Benachrichtigungen ohne Outlook/Teams planen | – |
| 29.11.2026 | AI Builder | – | KI-Hub erreichbar, Modell „Receipt Scanning Model“ in der Umgebung vorhanden; Guthaben erst beim ersten Lauf (Phase 5) prüfbar | – |
| 29.11.2026 | Copilot Studio | In SpesenSnap Dev blieb die Seite zweimal leer | In der Standardumgebung öffnet es (neue Oberfläche); vor Phase 7b erneut prüfen | – |

## Offene Punkte

- [x] Smoke-Test (Phase 0.3)
- [ ] Canvas-App auf Dataverse erstmals starten (Phase 3) – letzter offener Lizenz-Check
- [ ] Benachrichtigungen ohne Teams/Outlook klären (Phase 4)
- [ ] Copilot Studio in SpesenSnap Dev erneut öffnen
- [ ] Zwei doppelte Developer-Umgebungen löschen (leer, vom 28.11.) – noch nicht freigegeben
- [ ] GitHub-Repository `spesensnap` anlegen und dieses Gerüst hochladen

## 29.11.2026 – Phase 3: App-Code
- Sieben Screens als pa.yaml (Schema v3.0) geschrieben und gegen das Microsoft-Schema validiert: 89 Steuerelemente, 0 Fehler.
- App.Formulas (Farben, Rolle, IstGenehmiger, IstBuchhaltung) separat, weil App-Code nicht einfügbar ist.
- Bekannte Handarbeit: „Bild hinzufügen“ auf scrErfassen, App.Formulas, StartScreen.
- Lehre: Formeln mit „: “ im Text müssen in YAML als Block (`|-`) stehen.

## 29.11.2026 – Phase 3: App automatisch angelegt
- Canvas-App „SpesenSnap“ in der Lösung SpesenSnap angelegt; Datenquellen: Spesenbelege, Spesenkategorien, Rollenzuordnungen.
- Einfügen per Zwischenablage ging im Browser-Fenster nicht. Stattdessen: je ein Muster-Steuerelement in Studio, Export der Lösung, Steuerelemente der 7 Screens per Generator im msapp-Format (Controls/*.json) erzeugt, Lösung per Dataverse-API importiert.
- Probleme und Lösungen:
  - Studio liest Src/*.pa.yaml nicht → Controls-JSON erzeugen.
  - Spalte „Status“ kollidiert mit statecode → Anzeigename „Belegstatus“.
  - Lösungsimport überschrieb die Umbenennung → nach Umbenennen neu exportieren.
  - Kategorie-Dropdown liefert Name statt Value → ForAll(…, {Value: Name}).
  - Navigate in OnVisible ist nicht erlaubt → Hinweis per Notify.
  - Rechtecke ohne X/Y → explizit 0.
- Ergebnis: App-Prüfung 0 Formelfehler; Vorschau zeigt Start (Kennzahlen 1/1/1) und Meine Belege (5 Testbelege mit Status-Chips).
- Offen: neueste Version (10) veröffentlichen, dann Handytest inkl. Kamera.

## 29.11.2026 – Phase 4: Freigabe-Flow
- App-Version 10 (0 Formelfehler) veröffentlicht.
- In der Lösung angelegt: Umgebungsvariable `ssn_StandardGenehmiger`, Verbindungsreferenzen `ssn_Dataverse` und `ssn_Genehmigungen`, Cloud-Flow „SSN Freigabe starten“ (per Dataverse-API, Definition in flows/).
- Entscheidung: keine E-Mail-Benachrichtigung (kein Outlook/Teams mit dem Uni-Konto; Mail-Connector bewusst nicht genutzt). Info läuft über App-Status und Genehmigungscenter.
- Tests: Einreichen, Genehmigen, Ablehnen mit Kommentar, Standardgenehmiger, erneutes Einreichen nach Ablehnung – alle bestanden. Catch-Pfad noch nicht provoziert.
- Testbeleg SP-01005 („Parkhaus Testplatz (Fallback-Test)“, Antragsteller max.muster@beispiel.de) neu angelegt.

## 29.11.2026 – Phase 5: KI-Belegerkennung
- AI Builder „Receipt Scanning Model“ per Dataverse-Aktion `Predict` getestet. Das Modell liefert Händler, Datum, Summe, MwSt, Trinkgeld und Uhrzeit, aber keine Währung.
- 15 Testbelege gemessen: Händler 15/15, Datum 14/15, Betrag 14/15, MwSt 11/15, Ø 4,7 s. Details in ki/README.md, Werte in der Messtabelle.
- Einbau in die App: Datenquelle „Belegverarbeitung“; btnWeiter ruft `Predict` auf und befüllt die Felder vor, Fallback KI-Status „Fehlgeschlagen“. App-Prüfung 0 Fehler, Version 11 veröffentlicht.
- Problem: Feldwerte sind Records (`.Value.Text`), nicht Text → `ki.Total.Value.Text`, Umrechnung mit `Value(…, "de-DE")`.
- Hinweis von Power Apps: kein Copilot-Credit-/AI-Builder-Guthaben in der Umgebung eingetragen; Aufrufe liefen trotzdem (je 8 Copilot Credits laut Antwort).
- Offen: Handytest (Kamera → KI-Vorschlag → einreichen), Stoppuhr-Vergleich manuell vs. KI (je 5 Belege).

## 29.11.2026 – Feinschliff Erfassen-Screen und zweiter KI-Lauf
- Foto-Bereich: Platzhalterbild entfernt (UploadedImage1.Image = AddMediaButton1.Media), Fläche vor dem Foto komplett weiß, Hinweistext „Tippen, um den Beleg zu fotografieren oder ein Foto auszuwählen“, Rand 2 px. Version 12 veröffentlicht.
- 6 fotorealistische KI-generierte Bons (Gemini) gemessen: Datum 6/6, Betrag 6/6, MwSt 5/6, Händler 6/6 Firmenname (davon 4× GmbH statt Ladenname).

## 29.11.2026 – Phase 6: Doppelbelege, Erinnerung, Export
- **Doppelbeleg-Prüfung:** Beim Einreichen sucht die App einen anderen Beleg mit gleichem Händler, Datum und Betrag. Treffer → gelbe Warnung mit der Belegnummer; erst ein zweites Tippen reicht trotzdem ein. Test mit SP-01006 (Kopie von SP-01001): Warnung „Möglicher Doppelbeleg: SP-01001 …“ erscheint, Beleg blieb Entwurf.
- **Erinnerung:** Flow „SSN Erinnerung“ (täglich 08:00) markiert Belege, die seit über 3 Tagen auf Freigabe warten (`Letzte Erinnerung`). App: roter Hinweis auf der Startseite für Genehmiger, „erinnert TT.MM.“ in der Freigabeliste. Manueller Lauf: SP-01001 markiert.
- **Export:** Knopf „CSV kopieren“ in Buchhaltung (Semikolon-CSV für deutsches Excel: Belegnummer, Datum, Händler, Kategorie, Brutto, MwSt, Antragsteller). Test: 3 genehmigte Belege im November.
- Problem: `Copy()` wird in der Studio-Vorschau und in eingebetteten Browsern blockiert („Fehler beim Kopieren von Text in die Zwischenablage“). Lösung: Das CSV erscheint zusätzlich in einem Textfeld unten zum Markieren und Kopieren, mit „Schließen“.
- Problem: Nach einem Studio-Durchlauf reagierten Galerie-Einträge nicht mehr auf Tippen (`Select(Parent)` ohne OnSelect der Galerie). Lösung: Jedes Element in den drei Galerien navigiert direkt zu scrDetail.
- App per Lösungsimport aktualisiert (live), beide Flows aktiv.
- Offen: Catch-Pfad des Freigabe-Flows provozieren, Handytest.

## 30.11.2026 – Phase 7a: Auswertung in der App
- Neuer Screen „Auswertung“ (Genehmiger/Buchhaltung): Zeitraum, 4 Kennzahlen, Balken nach Kategorie. Knopf auf der Startseite. Per Lösungsimport live.
- Gegencheck November mit Dataverse-Abfrage: Summe 84,49 € (3 Belege), 1 wartend, Ø 6,45 Std. bis zur Entscheidung, Ablehnungsquote 25 % (1 von 4) – alle vier Werte stimmen. Screenshot: docs/screenshots/auswertung.png.
- Problem: „Teilung durch null“ beim ersten Laden (Balkenbreite, solange die Collection leer ist) → Nenner mit `Max(1, …)` abgesichert.
- Problem: Ablehnungsquote zeigte 0 % statt 25 %, weil `Text(…, "0%")` nicht mit 100 multipliziert → `Text(Round(100 * ab / ent, 0)) & " %"`.
- Power BI (7.2) bewusst weggelassen: bräuchte Power BI Desktop lokal; im README als Ausbaustufe genannt.

## 30.11.2026 – Phase 7b gestartet: Copilot-Studio-Agent
- Copilot Studio öffnet jetzt in „SpesenSnap Dev“ (neue Oberfläche, Reiter Erstellen · Vorschau · Auswerten · Bereitstellen · Überwachen; Hinweis „verwendet Copilot-Guthaben“).
- Agent „SpesenSnap-Assistent“ angelegt: Sprache Deutsch, Lösung SpesenSnap, Schemaname ssn_spesensnapAssistent. Vorlage „dialogfähiger Agent“ (in der Oberfläche als Customer-Assist-Agent bezeichnet).
- Beschreibung und Anweisungen (Rolle, Grenzen, Antwortformat) eingetragen; Werkzeug-Abschnitt folgt mit den Flows.
- Smoke-Test in der Vorschau: Begrüßung auf Deutsch; „Wie wird das Wetter morgen?“ → „Ich kann nur bei SpesenSnap, deinen Belegen und der Spesenrichtlinie helfen.“ Keine Lizenzsperre.
- Abweichung vom Bauplan: Tool 4 „Genehmiger erinnern“ sendet keine Mail/Teams-Nachricht (nicht verfügbar), sondern setzt „Letzte Erinnerung“; der Genehmiger sieht das in der App.
- Nächste Schritte: Einstellungen (Authentifizierung, allgemeines Wissen aus), Spesenrichtlinie als Wissen, 4 Agent-Flows, Themen, 12 Testfälle.

## 30.11.2026 – Phase 7b: Copilot-Studio-Agent „SpesenSnap-Assistent“
- 4 Agent-Flows per Dataverse-API in der Lösung angelegt und im Agenten als Tools angebunden; Spesenrichtlinie (fiktiv) als Wissensdatei; Anweisungen nach Bauplan; allgemeines Modellwissen aus.
- Lizenz: Standard-Agent lässt sich mit dem Uni-Konto nicht speichern („Benutzerlizenz nicht gefunden“). Nutzbar ist nur der guthabenbasierte Typ ohne Microsoft-Anmeldung → Nutzer-E-Mail aus Umgebungsvariable `ssn_AgentDemoNutzer` statt `System.User.Email` (weiterhin fest, nie aus dem Chat).
- Tests im Testbereich: 12/12 bestanden (Details und Soll-Werte in agent/README.md, Screenshots in docs/screenshots/agent/).
- Korrekturen unterwegs: identische Antwort-Schemas je Flow; `<order alias>` aus aggregierter FetchXML entfernt; `statusfilter` zum Pflichtfeld gemacht; Bestätigungstext für das Erinnerungs-Tool.
- Testdaten: Bei SP-01001 „Letzte Erinnerung“ für den Erfolgstest zurückgesetzt; der Agent hat sie danach neu gesetzt.

## 30.11.2026 – Phase 8/9: Prüfen, absichern, dokumentieren
- Handytest (SP-01007, 29.11.): Foto → KI „Erkannt“ → eingereicht → Genehmiger gesetzt. **Fehler gefunden:** MwSt 7.564 statt 75,64 (KI liefert „75.64“, App las de-DE). Korrektur: Format am Text erkennen (Komma → de-DE, nur Punkt → en-US, beides → Reihenfolge entscheidet). Wert bei SP-01007 auf 75,64 korrigiert.
- App-Checker (aus dem Export gelesen): 0 Fehler, 14 Hinweise → TabIndex für Zurück-Pfeile und Galerien, AccessibleLabel für Galerien und Foto-Knopf, Summenzeile Buchhaltung direkt aus der Datenquelle statt `CountRows(galBuch.AllItems)`. Per Lösungsimport live, Rauchtest ok.
- docs/testplan.md, docs/sicherheit.md, docs/cv-und-linkedin.md, video/drehbuch.md, neues Architekturbild, Screenshots, README überarbeitet.
- Lösung exportiert (nicht verwaltet), E-Mail/Org-URL/Umgebungs-ID ersetzt, als ZIP und entpackt unter solution/.
- Catch-Pfad getestet: Standardgenehmiger kurz auf ungültigen Wert (eigener Umgebungsvariablenwert), Testbeleg SP-01008 (catch.test@beispiel.de) eingereicht → Genehmigung scheitert → Entwurf mit Hinweis. Testwert wieder gelöscht, Flow neu geladen. Achtung: Flows lesen Umgebungsvariablen erst nach Aus-/Einschalten neu.

## 01.12.2026 – Stoppuhr und Demo-Video

- Stoppuhr (Noah): Erfassung mit KI dauert 7–12 s vom Foto bis zum vorausgefüllten Formular; echte Bons per Handykamera und eingefügte Testbelege etwa gleich schnell. Vergleich mit reiner Handeingabe noch offen (A10).
- Demo-Video aufgenommen und selbst auf YouTube hochgeladen: https://youtu.be/_A3UUR_Rngw. Link in README und CV/LinkedIn-Texten ergänzt.

## 01.12.2026 – Phase 10: Aufräumen und Ausbau

- **Umgebungen:** Die zwei doppelten Developer-Umgebungen vom 28.11. gelöscht (Freigabe von Noah). Eine war leer, in der anderen lag nur ein unbenannter Canvas-App-Entwurf „App“. Das Admin Center meldet: keine Wiederherstellung möglich (0 Tage). „SpesenSnap Dev“ bleibt.
- **Belegverlauf:** neue Tabelle `ssn_belegverlauf` (per Web-API, in der Lösung), zwei Flows, Altdaten nachgetragen (32 Einträge), Zeitleiste im Detail-Screen. Tests F8–F11 bestanden.
- **Problem:** Formel im Studio getippt, Fehler „Ungültige Anzahl von Argumenten“. **Ursache:** Das Studio läuft auf Deutsch, dort trennt `;` Argumente und `;;` verkettet Befehle, Dezimalzahlen mit Komma. Im Repo bleibt die neutrale Schreibweise mit `,`.
- **Problem:** Strg+V eines Buttons im Studio ging nicht (Zwischenablage im eingebetteten Browser gesperrt). **Lösung:** neuen Button einfügen und Eigenschaften setzen.
- **DATEV-Export:** Spalte Sachkonto der Kategorien mit SKR03-Konten befüllt (Demo), Knopf „DATEV-Export“ in Buchhaltung. Ergebnis für November nachgerechnet. Grenzen in docs/datev/README.md.
- **Nebenbefund:** SP-01009 (Buchhandlung, 3,00 €, MwSt 0,20 €) passt zu 7 % Buchpreis-MwSt, der Betrag ist also plausibel. SP-01007 (IKEA 511,67 €) steht in der Kategorie Bewirtung und hat einen gemischten Steuersatz; SP-01011 hat Belegdatum 2023. Beides fällt im DATEV-Export auf.

## 01.12.2026 – Phase 10: Power-BI-Bericht

- Power BI Desktop (auf Noahs PC): Bericht als **Power-BI-Projekt (.pbip)** gespeichert. Datenmodell in TMDL (3 Tabellen, 2 Beziehungen, 6 Measures), Bericht im PBIR-Format (9 Visuals). Beides per Skript erzeugt (scripts/powerbi_generator.py), danach in Desktop geöffnet, aktualisiert und gespeichert.
- **Problem:** Die Anmeldung in Power BI Desktop mit dem Uni-Konto klappte nicht, der Dataverse-Connector braucht sie aber. **Lösung:** Daten über die Dataverse-Web-API (Browser-Sitzung) als CSV exportiert, E-Mail-Adressen durch Namen ersetzt; Pfad als Parameter `DatenOrdner`. Produktiv: Umstellung auf `CommonDataService.Database`.
- **Problem:** Im Speichern-Dialog ließ sich kein neuer Ordner anlegen. **Lösung:** Ordner vorher angelegt und den vollständigen Pfad ins Feld „Dateiname“ getippt.
- Prüfung: Genehmigte Ausgaben 1.004,21 €, 1 offene Freigabe, Ø 16,4 Std. Durchlaufzeit (8 Belege), Ablehnungsquote 13 % (1 von 8). In Python aus der CSV nachgerechnet, alles gleich.
- Der Bericht zeigt Datenfehler aus den Handytests (IKEA als Bewirtung, Belegdatum 2023/2025). Sie stehen in powerbi/README.md.

## 01.12.2026 – Stoppuhr mit KI (A9, genau)

- 4 Belege mit KI: 8,2 / 10,0 / 11,4 / 7,5 s, Ø 9,3 s (zuerst versehentlich als Handeingabe eingetragen, korrigiert).
- Handeingabe (A10): Noah schätzt 20–25 s; Messung steht aus, deshalb noch keine Ersparnis in README/CV.

## 01.12.2026 – Stoppuhr Handeingabe (A10)

- 4 Belege von Hand: 17,0 / 22,5 / 25,0 / 20,1 s, Ø 21,2 s. Mit KI (A9): Ø 9,3 s → rund 56 % schneller (Faktor 2,3).
- Grenzen: je 4 Belege, ein Tester, gestoppt bis zum ausgefüllten Formular (Prüfen vor dem Einreichen nicht enthalten). In README, Testplan und CV-Texten eingetragen.
