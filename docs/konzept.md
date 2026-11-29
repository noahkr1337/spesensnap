# SpesenSnap – Konzept (Phase 1)

## 1. Rollen und User Stories

| Rolle | Darf | User Story |
| --- | --- | --- |
| Mitarbeiter | Belege erfassen und einreichen, eigene Belege und Status sehen, abgelehnte überarbeiten | „Ich will einen Beleg in unter einer Minute erfassen, damit ich keine Zettel sammeln muss.“ |
| Genehmiger | offene Belege sehen, per Klick freigeben oder ablehnen (mit Kommentar) | „Ich will direkt in Teams freigeben, ohne ein extra Portal zu öffnen.“ |
| Buchhaltung | genehmigte Belege sehen, als ausgezahlt markieren, exportieren | „Ich will genehmigte Belege gesammelt exportieren.“ |
| Admin | Kategorien und Rollen pflegen | – |

## 2. Status-Ablauf

```mermaid
stateDiagram-v2
    [*] --> Entwurf
    Entwurf --> Eingereicht: Einreichen
    Eingereicht --> Genehmigt: Genehmiger stimmt zu
    Eingereicht --> Abgelehnt: Genehmiger lehnt ab (Kommentar)
    Abgelehnt --> Eingereicht: überarbeitet und erneut eingereicht
    Genehmigt --> Ausgezahlt: Buchhaltung
    Ausgezahlt --> [*]
```

Regeln:

- Nur „Entwurf“ und „Abgelehnt“ sind bearbeitbar; „Genehmigt“ und „Ausgezahlt“ sind gesperrt.
- Entscheidungen fallen ausschließlich über den Genehmigungsprozess (eine Quelle der Wahrheit), nicht zusätzlich in der App.

| Status | Interner Wert (bei Anlage in dieser Reihenfolge) |
| --- | --- |
| Entwurf | 100000000 |
| Eingereicht | 100000001 |
| Genehmigt | 100000002 |
| Abgelehnt | 100000003 |
| Ausgezahlt | 100000004 |

## 3. Geschäftsregeln

| Regel | Priorität | Testbeleg |
| --- | --- | --- |
| Pflichtfelder: Foto, Händler, Datum, Betrag, Kategorie | Muss | – |
| Betrag größer 0, Datum nicht in der Zukunft | Muss | – |
| Genehmigung durch zugeordnete Führungskraft, Fallback-Genehmiger | Muss | – |
| Doppelbeleg-Warnung (gleicher Händler, Datum, Betrag) | Soll | SSN-02 / SSN-14 |
| Erinnerung an den Genehmiger nach 3 Tagen | Soll | – |
| Warnung bei Belegen älter als 90 Tage | Kann | SSN-13 |
| Zweite Freigabe ab 500 € | Kann | SSN-12 |

## 4. Screens

| Nr. | Screen | Inhalt | Sichtbar für |
| --- | --- | --- | --- |
| 1 | scrStart | Begrüßung, 3 Kennzahlen (Entwürfe, Eingereicht, Genehmigt im Monat), „Beleg erfassen“, Navigation | alle |
| 2 | scrErfassen | Foto aufnehmen/auswählen, Vorschau, Hinweis zur Fotoqualität, „Weiter“ | alle |
| 3 | scrPruefen | Formular mit KI-Vorschlägen, Banner „Von der KI erkannt – bitte prüfen“, Einreichen / Entwurf / Verwerfen | alle |
| 4 | scrMeineBelege | Suche, Statusfilter, Liste mit farbigen Status-Chips (mit Text) | alle |
| 5 | scrDetail | alle Felder, Foto groß, Statusverlauf, Kommentar des Genehmigers | alle |
| 6 | scrFreigaben | offene Belege des Genehmigers (Entscheidung in Teams/Outlook) | Genehmiger, Admin |
| 7 | scrBuchhaltung / scrAuswertung | genehmigte Belege, „Ausgezahlt“, Export, Diagramm nach Kategorie | Buchhaltung, Admin |

## 5. Namenskonventionen

| Objekt | Konvention | Beispiel |
| --- | --- | --- |
| Lösungs-Präfix | ssn | ssn_spesenbeleg |
| Screens | scr + Name | scrStart, scrPruefen |
| Steuerelemente | Kürzel + Name | btnEinreichen, txtHaendler, galBelege |
| Variablen | gbl global, loc Kontext, col Collection | gblBeleg, locBusy, colAusgaben |
| Flows | SSN + Zweck | SSN Freigabe starten |
| Schemanamen | ohne Umlaute, selbst gesetzt | ssn_haendler, ssn_belegdatum |

## 6. Umgebung

| Feld | Wert |
| --- | --- |
| Name | SpesenSnap Dev |
| Typ | Entwickler, nicht verwaltet, Dataverse |
| URL | <deine-org>.crm4.dynamics.com |
| Umgebungs-ID | <umgebungs-id> |
| Lizenz | Uni Augsburg: Office A3, Copilot Chat (Basic); Power Apps Developer Plan |
| Herausgeber | Noah Kranich, Präfix ssn, Optionswert-Präfix 10000 |
| Lösung | SpesenSnap 1.0.0.0 |

## 7. Tatsächliche Tabellen und Namen (angelegt am 29.11.2026)

| Anzeigename | Logischer Name | Entity-Set (OData) |
| --- | --- | --- |
| Spesenbeleg / Spesenbelege | ssn_spesenbeleg | ssn_spesenbelegs |
| Spesenkategorie / Spesenkategorien | ssn_kategorie | ssn_kategories |
| Rollenzuordnung / Rollenzuordnungen | ssn_rollenzuordnung | ssn_rollenzuordnungs |

Hinweis: Die Tabelle heißt in Power Apps **Spesenkategorien**, nicht „Kategorien“, weil Dataverse bereits eine Standardtabelle „Kategorien“ hat. In den Formeln des Plans `Kategorien` daher durch `Spesenkategorien` ersetzen.

Spalten Spesenbeleg: ssn_belegnummer (Autonummer SP-{SEQNUM:5}), ssn_haendler, ssn_belegdatum (nur Datum), ssn_bruttobetrag, ssn_mwstbetrag, ssn_waehrung (EUR/CHF/USD), ssn_kategorie (Lookup), ssn_zahlungsart (Privat ausgelegt/Firmenkarte/Bar), ssn_anlass, ssn_belegfoto (Bild, Primärbild), ssn_status, ssn_antragstelleremail, ssn_genehmigeremail, ssn_eingereichtam, ssn_entschiedenam, ssn_entschiedenvon, ssn_kommentargenehmiger, ssn_kistatus (Nicht geprüft/Erkannt/Fehlgeschlagen/Manuell), ssn_letzteerinnerung.

Spalten Rollenzuordnung: ssn_name („E-Mail“, Primärspalte), ssn_anzeigename, ssn_rolle (Mitarbeiter 100000000, Genehmiger 100000001, Buchhaltung 100000002, Admin 100000003), ssn_genehmigeremail, ssn_aktiv.

Oberflächen-Hinweis: Die Dataverse-Aktion „Zeilen auflisten“ heißt im deutschen Power Automate derzeit „Listenzeilen“.
