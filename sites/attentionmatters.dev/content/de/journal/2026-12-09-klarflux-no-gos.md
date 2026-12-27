---
title: "Erst mit Fahrlehrer, dann allein"
seoTitle: "Shadow Mode: Wann darf eine KI selbst aussortieren?"
description: "Ein KI-Filter läuft erst im Schattenmodus mit. Wie der Vergleich mit behaltenen Beispielen zeigt, ob er aussortieren darf, und was danach prüfbar bleibt."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "ki-filter"]
---

## Kontext

Ein Filter darf erst dann etwas aussortieren, wenn sich gezeigt hat, wie gut er urteilt. Denn was er zu Unrecht weglässt, sieht danach niemand mehr. In klarflux, einer Software, die Stellenanzeigen vorsortiert, gleicht eine Prüfung ab, was eine Anzeige zwingend verlangt und was der Nutzer ausgeschlossen hat, seine No-Gos.

[Gestartet](https://github.com/attentionmatters-dev/klarflux/pull/217) ist sie bewusst im {{< g "shadow-mode" >}}Schattenmodus{{< /g >}}: Sie schrieb ihre Ergebnisse auf, ohne die Auswahl zu ändern. Das ist wie bei einem Fahrschüler, der zuerst neben dem Fahrlehrer mitfährt und an jeder Kreuzung sagt, was er tun würde. Ans Steuer darf er erst, wenn seine Antworten stimmen.

## Vorgehen

Die Prüfung ist zweigeteilt. Ein kleines Sprachmodell liest aus der Anzeige nur Fakten heraus, etwa die Vertragsart, und bekommt die No-Gos dabei gar nicht zu sehen. Den Vergleich macht danach normaler Code, nachvollziehbar und testbar. Fehlt eine Angabe, lautet das Ergebnis „unklar“, und daraus wird nie ein Ausschluss.

Im Schattenmodus haben wir die Ergebnisse mit Anzeigen verglichen, über die schon ein Mensch entschieden hatte. Die wichtigste Frage war dabei: Hätte die Prüfung etwas aussortiert, das behalten wurde? In zwei Prüfläufen kam das nicht vor, und erst danach habe ich sie zum Aussortieren freigegeben.

## Ergebnis

Anzeigen mit einem Konflikt verschwinden jetzt aus der Auswahl, aber nicht spurlos: Sie stehen mit dem Grund in einer eigenen Liste. Einer Auswahl kann ich nur vertrauen, wenn ich sehe, was sie weglässt. Hat der Nutzer eine Anzeige ausdrücklich behalten, gilt immer seine Entscheidung und nicht die des Filters.

Zwei Prüfläufe garantieren nichts. Sie zeigen nur, dass die Prüfung keine der bisher behaltenen Anzeigen aussortiert hätte. Deshalb gehört der Blick in die Liste der aussortierten Anzeigen auch nach dem Einschalten dazu. Das Modell lernt bei alldem nicht dazu, gemessen wird nur, ob ihm zu trauen ist.

**Was ich daraus mitnehme:** Ein Shadow Mode, in dem eine KI-Entscheidung erst protokolliert und mit menschlichen Entscheidungen verglichen wird, senkt das Risiko beim Einschalten. Die Trennung von LLM-Extraktion und deterministischer Regel macht den Filter testbar. Die wichtigste Kennzahl davor sind die falschen Ausschlüsse, und danach braucht es einen Override, also den Vorrang der menschlichen Entscheidung, und eine prüfbare Liste.
