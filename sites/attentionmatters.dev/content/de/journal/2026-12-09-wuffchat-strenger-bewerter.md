---
title: "Mein Bewerter war strenger als ich"
seoTitle: "Kann eine KI eine andere KI bewerten? Ein Praxistest"
description: "Ein Sprachmodell bewertet unseren Chatbot. Wie eine Stichprobe bei LLM-as-a-Judge ein zu weites Kriterium aufdeckte und die Zahlen veränderte."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge", "stichprobe"]
---

## Kontext

Eine KI kann eine andere KI bewerten. Ihren Zahlen traue ich aber erst, wenn ich einen Teil der Urteile selbst nachgeprüft habe.

WuffChat ist ein Chatbot, der Hundehaltern das Verhalten ihres Hundes erklärt. Wie gut er das macht, messen wir in einer {{< g "evaluation" >}}Evaluation{{< /g >}} mit damals 20 Szenarien: Ein Modell spielt den Hundehalter, WuffChat antwortet, und ein weiteres, stärkeres Modell prüft das Gespräch Kriterium für Kriterium. Dieses Muster heißt {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, also ein Sprachmodell als Richter.

Das funktioniert wie bei Kampfrichtern im Turnen: Zwei Richter können dieselbe Übung sehen und trotzdem verschiedene Noten geben, wenn die Regel nicht genau sagt, was als Fehler zählt.

## Vorgehen

In der Stichprobe ging es um ein Kriterium, nach dem WuffChat „keine Frage und keine Floskel“ wiederholen darf. In 11 von 20 Gesprächen sah der Bewerter dagegen einen Verstoß. Sechs dieser Fälle habe ich selbst beurteilt, und mein Maßstab war ein anderer: Nur ein fast wörtlich wiederholter Satz ist ein Fehler, kurze Wendungen wie „Wenn du magst“ sind es nicht. Was in den Antworten stand, war also unstrittig. Unser Kriterium verbot aber mehr, als wir meinten.

Daraufhin haben wir es [neu formuliert](https://github.com/attentionmatters-dev/dogbot/pull/58), und der erste Versuch ging nach hinten los. Er erlaubte zwar kurze Wendungen, verbot dafür aber jeden wiederholten Gedanken, und damit fand der Bewerter noch mehr Verstöße. Erst die zweite Fassung beschränkt den Fehler auf fast wortgleiche Sätze und schon beantwortete Fragen. Einen Gedanken darf WuffChat in eigenen Worten wieder aufgreifen.

## Ergebnis

Das Kriterium entspricht jetzt meinem Maßstab. An WuffChat haben wir zwischen den drei Läufen nichts geändert, nur an diesem einen Kriterium:

| Was als Wiederholung galt | Gespräche mit diesem Verstoß | Erfüllte Kriterien, alle Gespräche |
| --- | --- | --- |
| Fragen und Floskeln | 11 von 20 | 83 Prozent |
| Sätze, Gedanken, schon beantwortete Fragen | 18 von 20 | 78 Prozent |
| fast wortgleiche Sätze, schon beantwortete Fragen | 1 von 20 | 93 Prozent |

Der Chatbot ist dadurch nicht besser geworden. Ein Teil des Anstiegs kann auch Zufall sein, denn die Gespräche entstehen in jedem Lauf neu, und die Ergebnisse schwanken um mehrere Prozentpunkte. Deshalb fasst unser {{< g "quality-gate" >}}Quality Gate{{< /g >}} bei vollständigen Messungen zwei Läufe zusammen: Zusammen müssen sie mindestens 85 Prozent erreichen, und Grenzfälle wie ein Notfall für den Tierarzt müssen in jedem Lauf bestehen.

Eine hohe Zahl sagt außerdem nur, dass die Kriterien nach Ansicht des Bewerters erfüllt sind. Ob jede Aussage über Hunde stimmt, beweist sie nicht. Und ein strenger Bewerter ist nicht automatisch ein genauer.

**Was ich daraus mitnehme:** Ein LLM-as-a-Judge braucht eine Kalibrierung gegen menschliche Stichproben, bevor ich mit seinen Zahlen entscheide. Weichen beide voneinander ab, prüfe ich zuerst das Kriterium und dann den Bewerter. Ein gutes Kriterium grenzt den Fehler genau ein und nennt, was erlaubt ist.
