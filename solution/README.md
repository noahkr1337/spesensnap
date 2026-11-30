# Lösung „SpesenSnap“ (Export vom 30.11.2026)

- `SpesenSnap_1_0_0_0_unmanaged.zip` – nicht verwaltete Lösung zum Importieren
- `src/` – derselbe Inhalt entpackt, damit Änderungen in Git lesbar sind (die großen, automatisch erzeugten Dateien `References/DataSources.json`, `Templates.json` und `Themes.json` der App liegen nur in der ZIP)

## Inhalt

| Bestandteil | Name |
|---|---|
| Tabellen | Spesenbeleg (`ssn_spesenbeleg`), Spesenkategorie (`ssn_kategorie`), Rollenzuordnung (`ssn_rollenzuordnung`) |
| Canvas-App | SpesenSnap (8 Screens) |
| Cloud-Flows | SSN Freigabe starten, SSN Erinnerung |
| Agent-Flows | SSN Agent Ausgaben auswerten, … Belegstatus abrufen, … Belege auflisten, … Erinnerung vermerken |
| Agent | SpesenSnap-Assistent (Copilot Studio) |
| Umgebungsvariablen | `ssn_StandardGenehmiger`, `ssn_AgentDemoNutzer` |
| Verbindungsreferenzen | `ssn_Dataverse`, `ssn_Genehmigungen` |

Die Wissensdatei des Agenten (Spesenrichtlinie) ist nicht Teil des Exports; sie liegt unter [agent/Spesenrichtlinie_SpesenSnap.md](../agent/Spesenrichtlinie_SpesenSnap.md) und wird nach dem Import im Agenten unter „Wissen“ als .txt hochgeladen.

## Redigiert

Vor dem Hochladen ersetzt: echte E-Mail → `genehmiger@beispiel.de`, Umgebungs-URL → `deine-org.crm4.dynamics.com`, Umgebungs-ID → Nullen. Beim Import in eine eigene Umgebung bindet Power Apps die Datenquellen neu.

## Importieren

1. Umgebung mit Dataverse (z. B. Power Apps Developer Plan), make.powerapps.com → Lösungen → Importieren → ZIP wählen.
2. Verbindungen herstellen: Microsoft Dataverse, Genehmigungen.
3. Umgebungsvariablen setzen: `ssn_StandardGenehmiger` (Fallback-Genehmiger), `ssn_AgentDemoNutzer` (nur für den Agenten ohne Anmeldung).
4. Flows einschalten, falls sie aus sind; App öffnen, Datenquellen bei Bedarf aktualisieren.
5. Testdaten: 6 Kategorien und eine Rollenzuordnung (eigene E-Mail, Rolle Admin) anlegen.
6. Agent: in Copilot Studio die Spesenrichtlinie als Wissen hochladen; bei vorhandener Lizenz in jedem Tool `nutzer_email` auf `System.User.Email` umstellen.
