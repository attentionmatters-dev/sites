---
title: "Wie findet man die Schwachstellen im eigenen System?"
seoTitle: "Sicherheitsrisiken finden, bevor etwas passiert"
description: "Wo fließen Daten, und wo überqueren sie eine Grenze? Wie ein Bedrohungsmodell von dieser Frage zu einem Risiko und einer Maßnahme führt, am Beispiel."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "llm", "open-source"]
---

## Kontext

Meine drei Projekte, die Plattform fruehlux, der Chatbot WuffChat und die Stellensuche klarflux, hatten schon Sicherheitsmaßnahmen, aber verstreut: hier eine Tabelle, dort eine Entscheidung, anderswo eine Regel in der Pipeline. Ob etwas fehlt, ließ sich so kaum sagen.

Die Polizei bietet für Wohnungen eine Einbruchschutzberatung an. Dabei geht jemand einmal ums Haus und fragt an jeder Tür und jedem Fenster: Wie käme man hier hinein, und was hält einen davon ab? Für Software heißt so ein Rundgang {{< g "threat-modeling" >}}Threat Modeling{{< /g >}}, und was dabei herauskommt, ist ein Bedrohungsmodell.

## Vorgehen

Statt nach Schwachstellen zu suchen, zeichnen wir zuerst auf, welche Daten wohin fließen. Interessant sind die Stellen, an denen sie eine Vertrauensgrenze überqueren, also aus einem Bereich, den wir kontrollieren, hinaus oder von außen hinein. Das sind die Türen und Fenster.

An jeder dieser Grenzen gehen wir dieselben sechs Fragen durch. Sie stammen aus STRIDE, einer verbreiteten Methode: Kann sich jemand als ein anderer ausgeben? Daten verändern? Etwas abstreiten? Etwas lesen, das nicht für ihn bestimmt ist? Den Dienst lahmlegen? Sich Rechte verschaffen?

Ein Beispiel aus WuffChat:

- **Datenfluss und Grenze:** Die Antwort des Sprachmodells wandert von unserem Server in den Browser des Besuchers. Dort verlässt sie den Bereich, den wir kontrollieren.
- **Bedrohung und Risiko:** Steckt in der Antwort Programmcode, könnte der Browser ihn ausführen. Das Risiko haben wir als niedrig eingestuft, abgesichert ist die Stelle trotzdem.
- **Maßnahme:** Die Seite zeigt Antworten [nur als reinen Text an](https://github.com/attentionmatters-dev/dogbot/blob/main/app/dogbot/static/app.js). Zusätzlich erlaubt eine {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} dem Browser nur Inhalte von der eigenen Adresse.

Zu jeder umgesetzten Maßnahme gehört ein Nachweis, zum Beispiel die Stelle im Code. Manche Risiken nehme ich bewusst in Kauf, und auch diese Entscheidung steht dann dort.

## Ergebnis

Alle drei Projekte haben jetzt ein Bedrohungsmodell im selben Format. Vollständig ist so ein Modell nie, denn es enthält nur, woran jemand gedacht hat. Deshalb fragt die Vorlage bei jeder Änderung am Code, ob sich auch das Bedrohungsmodell ändert, etwa durch einen neuen Dienst.

Unterwegs ist uns ein Fehler passiert: In einem öffentlichen Issue, also einem für alle lesbaren Aufgabeneintrag, standen kurz Details zu einer offenen Schwachstelle. Das ist, als hinge der Zettel mit dem offenen Kellerfenster an der Haustür. Seitdem gilt in allen drei Projekten die Regel, dass [offene Schwachstellen nur privat verfolgt werden](https://github.com/attentionmatters-dev/fruehlux/blob/main/SECURITY.md).

**Was ich daraus mitnehme:** Threat Modeling beginnt mit einem Datenflussdiagramm und den Vertrauensgrenzen darin. Mit STRIDE werden aus jeder Grenze konkrete Bedrohungen, und zu jeder gehört eine Entscheidung, zum Beispiel sie zu mindern oder zu akzeptieren, samt Nachweis. Wer öffentlich entwickelt, braucht außerdem einen festen Weg für offene Schwachstellen: privat verfolgen, erst beheben, dann darüber schreiben.
