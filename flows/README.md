# Flows

## SSN Freigabe starten

Automatisierter Cloud-Flow in der Lösung SpesenSnap. Definition: `SSN_Freigabe_starten.definition.json`; die E-Mail im Standardwert ist durch einen Platzhalter ersetzt.

| Schritt | Aktion | Zweck |
|---|---|---|
| Trigger | Dataverse: Zeile hinzugefügt oder geändert, Tabelle ssn_spesenbeleg, Spaltenfilter `ssn_status`, Zeilenfilter `ssn_status eq 100000001` | startet nur beim Einreichen |
| Try → Rolle suchen | Listenzeilen in ssn_rollenzuordnungs (E-Mail = Antragsteller, aktiv) | Genehmiger aus der Rollentabelle |
| Genehmiger bestimmen | `coalesce(Rolle.Genehmiger, Umgebungsvariable StandardGenehmiger)` | Fallback, wenn keine Rolle existiert |
| Genehmiger speichern | Zeile aktualisieren: ssn_genehmigeremail | damit scrFreigaben den Beleg anzeigt |
| Genehmigung | Starten und auf Genehmigung warten (Genehmigen/Ablehnen, erste Antwort), Timeout P14D | Entscheidung im Genehmigungscenter |
| Entscheidung auswerten | Bedingung outcome = Approve → Status Genehmigt, sonst Abgelehnt; jeweils Entschieden am/von und Kommentar | Rückschreiben in Dataverse |
| Catch (nach Fehler oder Zeitüberschreitung) | Beleg auf Entwurf zurücksetzen mit Hinweistext, Lauf als fehlgeschlagen beenden | nichts bleibt hängen |

Benachrichtigung: bewusst **ohne E-Mail**, weil Outlook und Teams mit dem Uni-Konto nicht nutzbar sind. Der Mitarbeiter sieht Status und Kommentar in der App (Meine Belege und Detail). Der Genehmiger bekommt die Anfrage im Power-Automate-Genehmigungscenter; die Benachrichtigungen der Genehmigung sind aktiviert.

Verbindungsreferenzen: `ssn_Dataverse` (Microsoft Dataverse), `ssn_Genehmigungen` (Genehmigungen). Umgebungsvariable: `ssn_StandardGenehmiger` (Text).

### Tests (29.11.2026)

| Test | Erwartung | Ergebnis |
|---|---|---|
| Beleg einreichen (SP-01002) | Genehmigung erscheint, Genehmiger gesetzt | bestanden |
| Genehmigen | Status Genehmigt, Entschieden am/von, Kommentar | bestanden |
| Ablehnen mit Kommentar (SP-01003) | Status Abgelehnt, Kommentar „Bewirtungsbeleg fehlt.“ | bestanden |
| Antragsteller ohne Rolleneintrag (SP-01005) | Standardgenehmiger greift | bestanden |
| Abgelehnten Beleg erneut einreichen (SP-01003) | neue Genehmigung startet | bestanden |
| Fehlerfall (Catch), 30.11.: ungültiger Standardgenehmiger, SP-01008 | Beleg zurück auf Entwurf | bestanden |

## SSN Erinnerung

Geplanter Cloud-Flow in der Lösung SpesenSnap. Definition: `SSN_Erinnerung.definition.json`.

| Schritt | Aktion | Zweck |
|---|---|---|
| Trigger | Wiederholung täglich 08:00 (W. Europe Standard Time) | einmal pro Arbeitstag prüfen |
| Überfällige Belege suchen | Zeilen auflisten in ssn_spesenbelegs, Filter `ssn_status eq 100000001 and ssn_eingereichtam lt addDays(utcNow(), -3)` | eingereicht und seit über 3 Tagen offen |
| Für jeden Beleg | Zeile aktualisieren: `ssn_letzteerinnerung = utcNow()` | Erinnerung festhalten |
| Anzahl | Compose mit der Anzahl | im Lauf-Verlauf sichtbar |

Weil es keine Mail gibt, erinnert die App selbst: Auf der Startseite sieht der Genehmiger einen roten Hinweis „1 Freigabe wartet seit über 3 Tagen“, und in „Freigaben“ steht bei jedem Beleg „· erinnert TT.MM.“.

Test (29.11.2026): manueller Lauf erfolgreich, SP-01001 (eingereicht 25.11.) wurde markiert; der Hinweis erscheint auf der Startseite.

## Agent-Flows (Phase 7b)

Vier Flows mit dem Trigger „Wenn ein Agent den Flow aufruft“ für den SpesenSnap-Assistenten: `SSN Agent Ausgaben auswerten`, `SSN Agent Belegstatus abrufen`, `SSN Agent Belege auflisten`, `SSN Agent Erinnerung vermerken`. Aufbau, FetchXML und Filter stehen in [agent/README.md](../agent/README.md). Die vollständigen Definitionen kommen mit dem Lösungsexport (Phase 9).


## Belegverlauf (Phase 10)

Zwei kleine Flows, damit die Detailansicht eine Zeitleiste zeigen kann. Die bestehenden Flows bleiben unverändert.

| Flow | Trigger | Was er schreibt |
|---|---|---|
| `SSN Verlauf protokollieren` · [Definition](SSN_Verlauf_protokollieren.definition.json) | Spesenbeleg hinzugefügt oder geändert, nur Spalte `ssn_status` | Status als Text, Zeitpunkt, Akteur (Antragsteller; bei Entscheidung „Entschieden von“; bei Auszahlung „Buchhaltung“), Kommentar bei Genehmigt/Abgelehnt/zurück auf Entwurf |
| `SSN Verlauf Erinnerung` · [Definition](SSN_Verlauf_Erinnerung.definition.json) | Spesenbeleg geändert, nur `ssn_letzteerinnerung`, Filter `ssn_letzteerinnerung ne null` | Eintrag „Erinnerung“ an den Genehmiger, egal ob sie vom täglichen Flow oder vom Chat-Assistenten kommt |

Warum zwei Flows: Der Dataverse-Trigger liefert keinen Vorher-Wert. Mit getrennten Spaltenfiltern weiß jeder Flow, was sich geändert hat. Altbelege wurden einmalig aus den vorhandenen Zeitstempeln nachgetragen.
