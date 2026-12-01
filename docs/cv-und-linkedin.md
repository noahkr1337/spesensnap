# Texte für Lebenslauf, LinkedIn und Interview

Alle Zahlen stammen aus den Tests in diesem Repository (Stand 01.12.2026). Eine Zeitersparnis gegenüber Handeingabe erst nennen, wenn sie gemessen ist (Test A10).

## Lebenslauf – Projekteintrag

**SpesenSnap – Spesen-App mit KI-Belegerkennung** (Power Platform, Portfolio-Projekt, Nov. 2026)
- Mobile Canvas-App (Power Apps, 8 Screens) mit Dataverse-Datenmodell, Rollen, Doppelbeleg-Prüfung, CSV-Export und Auswertung
- KI-Belegerkennung mit AI Builder: Foto bis vorausgefülltes Formular in 7–12 s; Betrag 14/15 und Datum 14/15 bei erzeugten Testbelegen, 6/6 bei fotorealistischen Bons; Mensch prüft jeden Vorschlag
- Freigabe-Workflow in Power Automate mit Fallback-Genehmiger, Fehlerbehandlung (Try/Catch) und täglicher Erinnerung; 6/6 Workflow-Tests bestanden (inkl. Fehlerpfad)
- Copilot-Studio-Agent mit 4 Agent-Flows (FetchXML-Aggregation) und Richtlinien-Wissen; nutzerbezogener Datenzugriff, Bestätigung vor Schreibaktionen; 12/12 Testfälle bestanden
- Als exportierbare Lösung mit Umgebungsvariablen und Verbindungsreferenzen dokumentiert (GitHub)

## LinkedIn – Beitrag (Vorschlag)

> Spesenabrechnung per Foto statt Abtippen: Ich habe mit der Microsoft Power Platform eine kleine Spesen-App gebaut. 📸
>
> Beleg fotografieren, KI füllt das Formular, Genehmiger entscheidet mit einem Klick, Buchhaltung exportiert. Dazu ein Chat-Assistent, der Fragen wie „Wie viel habe ich im November abgerechnet?“ exakt aus der Datenbank beantwortet und nichts selbst rechnet.
>
> Was ich gelernt habe:
> • Lizenzen bestimmen die Architektur, nicht umgekehrt.
> • Zahlenformate sind die heimlichen Fehlerquellen („75.64“ ≠ „75,64“).
> • Ein Agent wird erst durch Leitplanken außerhalb des Modells verlässlich.
>
> Tech: Power Apps · Dataverse · Power Automate · AI Builder · Copilot Studio
> Code, Tests und ehrliche Grenzen: https://github.com/noahkr1337/spesensnap · Demo-Video: https://youtu.be/_A3UUR_Rngw

## Interview – kurze Antworten

| Frage | Antwortansatz |
|---|---|
| Was war die größte Herausforderung? | Die Lizenzlage: kein Teams/Outlook, kein Agent mit Anmeldung. Ich habe das Design angepasst (Genehmigungscenter, Erinnerung in der App, Demo-Nutzer im Agenten) und die Grenzen dokumentiert. |
| Wie stellst du sicher, dass die KI keinen Unsinn einträgt? | Die KI macht nur Vorschläge; jeder Wert wird vor dem Einreichen geprüft. KI-Status am Beleg; Fallback auf Handeingabe. Messung mit Soll-Werten. |
| Wie verhinderst du, dass jemand per Chat fremde Belege sieht? | Die E-Mail kommt aus der Konfiguration bzw. Anmeldung, nie aus dem Chat; jeder Flow filtert hart darauf; Eingaben werden maskiert. Getestet mit T8/T9. Produktiv zusätzlich Dataverse-Sicherheitsrollen. |
| Warum rechnet der Agent nicht selbst? | Sprachmodelle rechnen unzuverlässig, und Wissensquellen liefern nur Top-Treffer. Summen kommen per FetchXML-Aggregat aus Dataverse; T1 und T3 stimmen exakt mit der Datenbank. |
| Welchen Fehler hast du gefunden, den du nicht erwartet hast? | Beim Handytest stand die MwSt auf 7.564 € statt 75,64 €: Die KI liefert Punkt als Dezimaltrenner, die App las deutsches Format. Jetzt wird das Format am Text erkannt. |
| Was würdest du als Nächstes bauen? | Sicherheitsrollen, Agent mit Anmeldung in Teams, zweite Freigabestufe ab 500 €, Power BI, Pipeline Dev → Test → Prod. |
