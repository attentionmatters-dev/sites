---
title: "Offen für alle, mit Zaun"
seoTitle: "KI-Chat öffentlich machen und die Kosten begrenzen"
description: "Ein öffentlicher KI-Chat ohne Anmeldung kostet mit jeder Nachricht Geld. Wie mehrere Grenzen hintereinander das Risiko beschränken und was sie nicht leisten."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
---

## Kontext

Ein KI-Chat ohne Anmeldung hat ein besonderes Risiko: Jede Nachricht ruft ein Sprachmodell auf und kostet Geld, egal ob ein Mensch schreibt oder ein Programm. Für WuffChat, meinen Chatbot für Hundehalter, war deshalb zunächst ein Login vorgesehen. Ich wollte aber, dass jeder ihn sofort ausprobieren kann. Vorher musste feststehen, was im ungünstigsten Fall passiert.

## Vorgehen

Ein Freibad verlässt sich auch nicht auf eine einzige Vorkehrung. Es gibt eine Kasse, ein Drehkreuz und eine Höchstzahl an Gästen, und jede fängt etwas anderes ab. Nach diesem Muster haben wir mehrere Grenzen hintereinander gelegt, in der Security heißt das {{< g "defense-in-depth" >}}Defense in Depth{{< /g >}}:

- **Pro Besucher** gibt es nur wenige Probegespräche, und jedes Gespräch hat eine Höchstlänge.
- **Pro Zeitraum** begrenzt {{< g "rate-limiting" >}}Rate Limiting{{< /g >}}, wie viele Nachrichten von einer Adresse kommen dürfen.
- **Nach Herkunft** weist der Chat Anfragen ab, deren Angaben nicht zu seiner eigenen Seite passen. Das hält einen Teil unerwünschter Zugriffe fern. Es beweist nicht, dass ein Mensch schreibt, und verhindert nicht jeden Missbrauch.
- **Für alle zusammen** gilt ein Tagesbudget. Es rechnet mit dem Verbrauch, den der Anbieter des Modells meldet. Ist es aufgebraucht, ruft WuffChat das Modell bis zum nächsten Tag nicht mehr auf.

Als getrennte Sicherung gibt es zusätzlich eine Ausgabengrenze beim Anbieter des Modells.

Die Grenzen aus der Liste sitzen in WuffChat selbst und nicht in der Plattform, auf der es läuft, denn nur die Anwendung weiß, was eine Nachricht kostet.

Überlegt haben wir auch eine kleine Rechenaufgabe, die der Browser vor jedem Gespräch lösen muss. Ich habe mich dagegen entschieden, weil sie mehr Code bedeutet und am ungünstigsten Fall nichts geändert hätte.

## Ergebnis

Seit dem 11. Dezember ist WuffChat [ohne Anmeldung erreichbar](https://github.com/attentionmatters-dev/fruehlux/blob/main/apps/dogbot/ingress.yaml). Wer seine Probegespräche aufgebraucht hat, sieht einen Hinweis, wie er mir schreiben kann.

Die Grenzen haben Nebenwirkungen, die ich bewusst in Kauf nehme. Menschen hinter derselben Internetadresse, etwa in einem Büro, teilen sich ihre Probegespräche. Und ist das Tagesbudget leer, ist der Chat für alle zu, auch für jemanden, der gerade zum ersten Mal kommt. Das Budget stoppt weitere Aufrufe, sobald der gezählte Verbrauch die Grenze erreicht. Eine Garantie für die Rechnung ist das nicht, und die Verfügbarkeit ist damit ebenfalls begrenzt. Für eine kostenlose Vorschau passt das, für einen Dienst, auf den sich jemand verlässt, wäre es zu wenig.

**Was ich daraus mitnehme:** Vor der Öffnung eines LLM-Endpunkts zählt zuerst der ungünstigste Fall und nicht der normale Besucher. Rate Limiting und Origin-Prüfung verringern den Missbrauch, das Budget über alle Aufrufe begrenzt den möglichen Schaden. Was Besucher am Limit sehen, gehört mit in den Entwurf.
