---
title: "LLM-as-a-Judge"
seoTitle: "Was ist LLM-as-a-Judge? Erklärung mit Beispiel"
description: "Bei LLM-as-a-Judge bewertet ein Sprachmodell die Antworten eines anderen nach festen Kriterien. Warum Stichproben durch einen Menschen dazugehören."
match: ["LLM-as-a-Judge"]
---

Bei LLM-as-a-Judge bewertet ein Sprachmodell die Antworten eines anderen. Es bekommt das ganze Gespräch und eine Liste von Kriterien und entscheidet für jedes Kriterium, ob es erfüllt ist, mit Begründung. So lassen sich viele Antworten in kurzer Zeit prüfen, was von Hand sehr lange dauern würde.

Das ähnelt Kampfrichtern beim Turnen, die nach einem Regelwerk urteilen. Auch dort hängt die Note davon ab, wie eindeutig das Regelwerk sagt, was ein Fehler ist.

Ein Beispiel aus WuffChat, einem Chatbot für Hundehalter: Ein Kriterium verlangte, dass er keine Floskeln wiederholt. Der Bewerter zählte deshalb auch kurze Wendungen wie „Wenn du magst“ als Verstoß. Erst als ein Mensch einige dieser Urteile nachprüfte, zeigte sich, dass das Kriterium zu ungenau war: Es verbot mehr, als gemeint war. Jetzt zählen nur noch fast wortgleich wiederholte Sätze und Fragen, die schon beantwortet sind. [Der Beitrag dazu]({{< relref "/journal/2026-12-09-wuffchat-strenger-bewerter" >}}) zeigt, wie stark sich die Zahlen dadurch verändert haben.

Neutral oder unfehlbar ist ein solcher Bewerter nicht. Er kann zu streng, zu nachsichtig oder von Lauf zu Lauf verschieden urteilen. Deshalb gehören Stichproben durch einen Menschen dazu. Und ab welcher Punktzahl eine Antwort gut genug ist, muss jedes Projekt für sich festlegen.
