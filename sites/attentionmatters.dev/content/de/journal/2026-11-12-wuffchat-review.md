---
title: "Ein Gutachten vor dem Umbau"
seoTitle: "Was vor dem Umbau einer Anwendung zu klären ist"
description: "Bevor eine Anwendung umgebaut wird, lohnt ein ehrlicher Rückblick: Was hat getragen, was nicht, und was ist schon einmal gescheitert? Ein Beispiel."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
---

## Kontext

Wer eine Anwendung umbaut, ohne vorher zurückzuschauen, baut alte Fehler leicht wieder ein. Bei WuffChat, meinem Chatbot für Hundehalter, war diese Gefahr groß. Version 2 war 2025 online, folgte aber einem fest programmierten Gesprächsablauf. Ein erster Anlauf für Version 3 sollte das mit einer selbst gebauten Agenten-Logik lösen, und ich habe ihn im Sommer 2025 abgebrochen.

Bei einem alten Haus geht zuerst ein Gutachter durch den Bestand, bevor jemand den neuen Plan zeichnet. Genau so wollte ich den neuen Anlauf beginnen.

## Vorgehen

Dass ich [neu baue, statt Version 2 zu reparieren](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-001-rebuild-in-dogbot-repository.md), stand schon fest. Trotzdem stand am Anfang kein Code, sondern ein Rückblick auf Version 2. Er beantwortet drei Fragen:

- **Was hat getragen?** Ein Gespräch von Anfang bis Ende und Antworten, die aus der eigenen Wissensbasis kamen.
- **Was hat nicht getragen?** Passte eine Antwort nicht zum erwarteten Schritt, drehte sich das Gespräch im Kreis. Ob die Erklärungen gut waren, hat niemand gemessen. Und echte Nutzer gab es nicht, getestet habe nur ich.
- **Woran ist der letzte Anlauf gescheitert?** Ein Grund war: Der Agent verstand Name, Rasse und Anliegen, hakte sie aber nicht als erledigt ab und fragte deshalb immer wieder nach denselben Angaben.

Wo es ging, verweist der Rückblick auf die Stelle im alten Code. Claude hat ihn geschrieben und offene Punkte als Fragen an mich gestellt, statt sie zu erraten, zum Beispiel ob es echte Nutzer gab.

## Ergebnis

Am selben Tag haben wir die ersten sechs Architekturentscheidungen als {{< g "adr" >}}ADR{{< /g >}} aufgeschrieben. Getroffen hatte ich sie schon zwei Tage vorher, der Rückblick liefert die Belege dazu. Weil der feste Ablauf das Gespräch starr gemacht hat, [soll künftig das Modell das Gespräch führen](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-002-model-leads-the-conversation.md), und der Code setzt nur noch harte Grenzen, etwa für die Länge einer Nachricht. Weil niemand die Qualität gemessen hat, [wird ein {{< g "testset" >}}Testset{{< /g >}} zum Maßstab](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md). Dazu kamen Arbeitsregeln für die KI und eine automatische Prüfung jeder Änderung.

Ob Version 3 dadurch besser wird, weiß ich an diesem Tag noch nicht. Der Rückblick zeigt nur, welche Fehler ich kenne und was ich anders machen will.

**Was ich daraus mitnehme:** Vor einem Umbau gehört eine Retrospektive, die Belege nennt: was erreicht wurde, was nicht, und warum frühere Versuche gescheitert sind. Nützlich wird sie, wenn aus jeder Lesson Learned eine Entscheidung oder ein Prüfkriterium folgt, und Architecture Decision Records halten fest, welche Erfahrung dahintersteht.
