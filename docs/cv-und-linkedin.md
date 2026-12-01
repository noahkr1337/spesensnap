# Texte für Lebenslauf, LinkedIn und Interview

Alle Zahlen stammen aus den Tests in diesem Repository (Stand 01.12.2026). Zeitersparnis aus Test A9/A10: Ø 9,3 s mit KI gegenüber Ø 21,2 s von Hand (je 4 Belege, rund 56 %). Bei Nachfrage die kleine Stichprobe nennen.

## Lebenslauf – Projekteintrag

Abschnitt „Projekte“. Bei Bewerbungen auf Power-Platform- oder Low-Code-Stellen direkt nach dem Profil bzw. vor der Ausbildung.

**Lange Fassung**

**SpesenSnap – Spesen-App mit KI-Belegerkennung** · Portfolio-Projekt · 11/2026 – 12/2026
*Power Apps · Dataverse · Power Automate · AI Builder · Copilot Studio · Power BI*
- Mobile Canvas-App (8 Screens) mit Dataverse-Datenmodell, drei Rollen, Doppelbeleg-Prüfung und lückenlosem Belegverlauf
- KI-Belegerkennung mit AI Builder: Erfassung pro Beleg Ø 9 s statt Ø 21 s von Hand (rund 56 % schneller); Betrag bei 14 von 15 Testbelegen korrekt, jeder Vorschlag wird vom Menschen bestätigt
- Freigabe-Workflow in Power Automate mit Fallback-Genehmiger, Fehlerbehandlung und täglicher Erinnerung; 6/6 Workflow-Tests bestanden
- Chat-Assistent in Copilot Studio mit 4 Agent-Flows: exakte Summen aus der Datenbank, Zugriff nur auf eigene Belege; 12/12 Testfälle bestanden
- DATEV-Export (Buchungsstapel, SKR03) und Power-BI-Bericht, als Power-BI-Projekt in Git versioniert
- Code, Tests, Doku: github.com/noahkr1337/spesensnap · Demo-Video: youtu.be/_A3UUR_Rngw

**Kurze Fassung (für einen einseitigen Lebenslauf)**

**SpesenSnap – Spesen-App mit KI-Belegerkennung** · Portfolio-Projekt · 11/2026 – 12/2026
- Mobile Power-Apps-Lösung mit Dataverse, KI-Belegerkennung (AI Builder), Freigabe-Workflow (Power Automate), Chat-Assistent (Copilot Studio) und Power-BI-Bericht
- Gemessen: Erfassung pro Beleg Ø 9 s statt Ø 21 s von Hand; Betrag bei 14 von 15 Testbelegen richtig erkannt; 6/6 Workflow- und 12/12 Agent-Tests bestanden
- github.com/noahkr1337/spesensnap · Demo-Video: youtu.be/_A3UUR_Rngw

**Abschnitt „Kenntnisse“**

Microsoft Power Platform: Power Apps (Canvas, Power Fx), Dataverse, Power Automate, AI Builder, Copilot Studio · Power BI (Power Query, DAX) · Git/GitHub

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
| Spart die KI wirklich Zeit? | Gemessen mit Stoppuhr, je 4 Belege: Ø 9,3 s mit KI, Ø 21,2 s von Hand, also gut die Hälfte schneller. Von Hand muss man den Bon erst entziffern und dann abtippen. Ehrlich dazu: kleine Stichprobe, ein Tester, das anschließende Prüfen habe ich nicht mitgemessen. |
| Welchen Fehler hast du gefunden, den du nicht erwartet hast? | Beim Handytest stand die MwSt auf 7.564 € statt 75,64 €: Die KI liefert Punkt als Dezimaltrenner, die App las deutsches Format. Jetzt wird das Format am Text erkannt. |
| Was würdest du als Nächstes bauen? | Sicherheitsrollen, Agent mit Anmeldung in Teams, zweite Freigabestufe ab 500 €, Power BI, Pipeline Dev → Test → Prod. |
