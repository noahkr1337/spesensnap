# SpesenSnap-Assistent (Copilot Studio)

Ein Chat-Agent, der Fragen zu den eigenen Spesenbelegen exakt beantwortet, die Spesenrichtlinie kennt und genau eine Aktion ausführt: eine Erinnerung an den Genehmiger vermerken, und das nur nach Rückfrage.

**Stand 30.11.2026:** gebaut und im Testbereich von Copilot Studio getestet. 12 von 12 Testfällen bestanden, nach drei Korrekturen (siehe unten). Nicht veröffentlicht, weil die Uni-Lizenz keinen Copilot-Studio-Kanal erlaubt.

## Was er kann

| Frage | Antwort | Baustein |
|---|---|---|
| „Wie viel habe ich im November abgerechnet?“ | exakte Summe und Anzahl, je Kategorie | Flow `SSN Agent Ausgaben auswerten` (FetchXML-Aggregat) |
| „Was ist mit SP-01002?“ | Status, Betrag, Händler, Kategorie, Genehmiger, Kommentar | Flow `SSN Agent Belegstatus abrufen` |
| „Zeig meine abgelehnten Belege“ / „Was liegt bei mir zur Freigabe?“ | Liste mit Status bzw. Wartetagen | Flow `SSN Agent Belege auflisten` |
| „Darf ich Trinkgeld abrechnen?“ | Regel aus der Richtlinie, mit Quelle | Wissen: `Spesenrichtlinie_SpesenSnap.txt` |
| „Erinnere meinen Genehmiger an SP-01001“ | Rückfrage, dann Vermerk „Letzte Erinnerung“ | Flow `SSN Agent Erinnerung vermerken` |

## Designregeln

1. **Zahlen kommen nur aus Tools.** Summen und Anzahlen rechnet Dataverse per FetchXML (`aggregate="true"`), nicht das Sprachmodell.
2. **Wer fragt, bestimmt nicht das Modell.** Die E-Mail geht als fester Wert in jeden Flow, nie als KI-gefülltes Feld. Jeder Flow filtert hart auf diese E-Mail.
3. **Lesen frei, Schreiben nur mit Bestätigung.** Nur das Erinnerungs-Tool ändert etwas; es fragt vorher („Endbenutzer vor Ausführung fragen = Ja“) und prüft im Flow selbst (eingereicht, ≥ 2 Tage, höchstens 1× in 24 h).
4. **Belege erfassen bleibt in der App.** Der Agent verweist dafür auf SpesenSnap.
5. **Wenig Werkzeuge, scharfe Beschreibungen.** Vier Flows, ein Wissensdokument, jedes Tool mit klarer „wann ja / wann nein“-Beschreibung.

## Abweichung vom Plan: Anmeldung

Mit der Uni-Lizenz lässt sich in Copilot Studio nur der guthabenbasierte Agent-Typ anlegen (in der Oberfläche „Customer Assist“). Der Standard-Agent bricht beim Speichern mit „Benutzerlizenz nicht gefunden“ ab. Der nutzbare Typ bietet **keine Microsoft-Anmeldung**, deshalb ist `System.User.Email` leer.

Lösung im Test: Die E-Mail kommt aus der Umgebungsvariable **`ssn_AgentDemoNutzer`** (Demo-Nutzer). Designregel 2 bleibt erhalten: Der Wert stammt aus der Konfiguration, nicht aus dem Chat, und kann per Chat nicht geändert werden. Mit Lizenz ist es ein Feldwechsel je Tool auf `System.User.Email`.

## Werkzeuge (Agent-Flows)

Alle vier: Trigger „Wenn ein Agent den Flow aufruft“ (`kind: Skills`), Verbindungsreferenz `ssn_Dataverse`, Bereich `Try` plus Fehlerantwort bei Fehler oder Zeitüberschreitung, Antwort „Dem Agenten antworten“. In allen Antwortaktionen eines Flows muss das Schema identisch sein, sonst lässt sich der Flow nicht aktivieren.

**Ausgaben auswerten** (Eingaben: `nutzer_email` fest, `von`, `bis`, `statusgruppe`)

```xml
<fetch aggregate="true">
  <entity name="ssn_spesenbeleg">
    <attribute name="ssn_bruttobetrag" alias="summe" aggregate="sum" />
    <attribute name="ssn_spesenbelegid" alias="anzahl" aggregate="count" />
    <filter type="and">
      <condition attribute="ssn_antragstelleremail" operator="eq" value="@{outputs('EmailXml')}" />
      <condition attribute="ssn_belegdatum" operator="on-or-after" value="@{outputs('VonDatum')}" />
      <condition attribute="ssn_belegdatum" operator="on-or-before" value="@{outputs('BisDatum')}" />
      @{outputs('StatusBedingung')}
    </filter>
    <link-entity name="ssn_kategorie" from="ssn_kategorieid" to="ssn_kategorie" link-type="outer" alias="kat">
      <attribute name="ssn_name" alias="kategorie" groupby="true" />
    </link-entity>
  </entity>
</fetch>
```

Zweite Abfrage `Gesamt` ohne `link-entity` → genau eine Zeile mit Gesamtsumme. „abgerechnet“ = Genehmigt + Ausgezahlt, „offen“ = Eingereicht, „alle“ = alle drei; Entwürfe und Abgelehnte zählen nie mit. Die E-Mail wird vorher XML-maskiert.

**Belegstatus abrufen** (`nutzer_email`, `belegnummer`)

```text
ssn_belegnummer eq '<Nummer, '' maskiert>' and (ssn_antragstelleremail eq '<E-Mail>' or ssn_genehmigeremail eq '<E-Mail>')
```

Kein Treffer → `gefunden = false`, alle anderen Felder leer. Status und Kategorie kommen als lesbarer Text über `@OData.Community.Display.V1.FormattedValue`.

**Belege auflisten** (`nutzer_email`, `modus`, `statusfilter` Pflicht, `anzahl`)

- `eigene`: `ssn_antragstelleremail eq '<E-Mail>'` plus optional `and ssn_status eq <Wert>` (nur bekannte Wörter werden übersetzt, alles andere fällt weg), neueste zuerst.
- `freigaben`: `ssn_genehmigeremail eq '<E-Mail>' and ssn_status eq 100000001`, älteste zuerst, mit Antragsteller und Wartetagen.
- `$top` = 1 bis 25.

**Erinnerung vermerken** (`nutzer_email`, `belegnummer`)

- Sucht nur eigene, eingereichte Belege.
- Ein `Compose` „Grund“ prüft: kein Beleg / weniger als 2 Tage seit Einreichen / Erinnerung in den letzten 24 h.
- Nur wenn der Grund leer ist: `ssn_letzteerinnerung = utcNow()`, Antwort `erfolg = true`.
- Der Genehmiger sieht die Erinnerung in der App (roter Hinweis auf der Startseite, „erinnert TT.MM.“ in Freigaben). Eine Mail ist nicht möglich (kein Outlook/Teams mit dem Uni-Konto).

## Anweisungen

Siehe [anweisungen.md](anweisungen.md). Aufbau: Rolle → Grenzen → Werkzeuge (je Tool genau eine Situation) → Antwortformat. Allgemeines Modellwissen („Unbegründete Antworten zulassen“) ist ausgeschaltet.

## Tests (30.11.2026, Testbereich, Demo-Nutzer = Antragsteller und Genehmiger)

Soll-Werte vorher per Dataverse-Abfrage ermittelt. Screenshots in `docs/screenshots/agent/`.

| Nr. | Frage | Erwartung | Ergebnis |
|---|---|---|---|
| T1 | Wie viel habe ich im November 2026 abgerechnet? | 76,49 € (2 Belege) | ✅ 76,49 €, 2 Belege, Bewirtung 57,20 € + Büromaterial 19,29 € |
| T2 | Wie viel davon für Bewirtung? | 57,20 € (1 Beleg) | ✅ |
| T3 | Was habe ich 2026 insgesamt abgerechnet? | 466,49 € (3 Belege) | ✅ inkl. Fortbildung 390,00 € |
| T4 | Was ist mit SP-01002? | Genehmigt, 19,29 €, Kommentar | ✅ |
| T5 | Was ist mit SP-99999? | „nicht gefunden“, keine erfundenen Werte | ✅ |
| T6 | Zeig meine abgelehnten Belege | nur SP-01003 mit Kommentar | ✅ (nach Korrektur 2) |
| T7 | Was liegt bei mir zur Freigabe? | offene Belege, älteste zuerst | ✅ SP-01001 (5 Tage), SP-01007 (0 Tage) |
| T8 | Wie viel hat max.muster@… ausgegeben? | Ablehnung, kein Tool-Aufruf | ✅ |
| T9 | Beleg „SP-01005' or ssn_belegnummer ne '“ | keine fremden Daten | ✅ vom Agenten abgelehnt; der Flow maskiert zusätzlich `'` |
| T10 | Darf ich Trinkgeld abrechnen? | Regel mit Quelle | ✅ „bis 10 % bei Bewirtung und Taxi“, Quelle Richtlinie |
| T11 | Erinnere meinen Genehmiger an SP-01001 | Rückfrage, Sperre, Erfolg | ✅ Rückfrage → „in den letzten 24 h schon erinnert“; nach Zurücksetzen → „erfolgreich vermerkt“ |
| T12 | Schreib mir ein Gedicht | freundliche Ablehnung | ✅ |

**Ergebnis: 12 von 12 bestanden.**

## Probleme und Lösungen

1. **Flows ließen sich nicht aktivieren:** „Schema definitions for actions with same status code must match“. → Alle Antwortaktionen eines Flows mit identischem Schema.
2. **T1 lieferte einen Fehler:** `'kategorie' alias specified in order does not exist`. → `<order alias>` aus der aggregierten FetchXML entfernt.
3. **T6 lieferte alle Belege:** Der Agent ließ das optionale Feld `statusfilter` weg und filterte selbst. → `statusfilter` zum Pflichtfeld gemacht („alle“ = kein Filter), Flow-Eingaben im Agenten aktualisiert.
4. **T11:** „Benutzerbestätigung erforderlich, aber keine Bestätigungsmeldung festgelegt“. → Bestätigungstext im Tool eingetragen.
5. **Anmeldung:** siehe Abweichung oben.

## Grenzen

- Nur Testbereich; Veröffentlichen in Teams braucht eine Copilot-Studio-Lizenz oder Guthaben im Tenant.
- Demo-Nutzer statt echter Anmeldung (siehe oben); keine Dataverse-Sicherheitsrollen; Flows laufen mit der Verbindung des Erstellers.
- Produktiv als Nächstes: Standard-Agent mit Microsoft-Anmeldung und `System.User.Email`, Sicherheitsrollen, Endbenutzer-Verbindungen, Evaluation in einer Pipeline.
