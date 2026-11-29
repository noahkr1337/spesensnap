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
| Fehlerfall (Catch) | Beleg zurück auf Entwurf | noch nicht provoziert |
