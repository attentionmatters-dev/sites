---
title: "Muss eine KI ihr Wissen nachschlagen?"
seoTitle: "RAG oder Kontext: Muss eine KI ihr Wissen nachschlagen?"
description: "Braucht ein Chatbot RAG, oder passt sein Wissen in den Kontext? Im Vergleich war der Kontext schneller, ohne erkennbaren Unterschied in der Qualität."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
---

## Kontext

Ein Chatbot, der sich in einem Fachgebiet auskennen soll, braucht Zugang zu diesem Wissen. Dafür gibt es zwei Wege, wie in einer Küche: Entweder liegt das ganze Kochbuch aufgeschlagen neben dem Herd, oder für jedes Gericht geht jemand ins Archiv und holt das passende Rezept. Der zweite Weg ähnelt dem, was bei KI-Anwendungen als Retrieval-Augmented Generation bekannt ist, kurz RAG. Er kann sich lohnen, wenn das Archiv zu groß ist, um es jedes Mal ganz mitzulesen. Das Wissen von WuffChat, dem Chatbot für Hundehalter, ist dagegen überschaubar: 58 Einträge und eine Tabelle mit Hunderassen. Also war offen, ob wir dafür überhaupt ein Archiv brauchen.

## Vorgehen

Um das zu klären, haben wir beide Wege gebaut und verglichen, in einem {{< g "spike" >}}Spike{{< /g >}}, also einem kurzen Experiment für genau eine Frage. Im ersten Weg liest das Modell bei jeder Antwort die ganze Wissensbasis mit, das sind etwa 52.000 Tokens, also Wortstücke. Im zweiten sieht es nur ein Verzeichnis und ruft Einträge gezielt über ihre Kennung oder den Namen der Hunderasse ab. Eine Suche nach Ähnlichkeit in einer Vektordatenbank, wie sie bei RAG verbreitet ist, haben wir nicht getestet. Beide liefen zweimal durch dieselben 15 Szenarien, mit demselben Modell und denselben Anweisungen.

## Ergebnis

Mit dem offenen Kochbuch ging es schneller, und einen Unterschied in der Qualität konnten wir nicht erkennen. Eine Antwort dauerte im Median knapp zwei Sekunden, mit Nachschlagen waren es 3,5 bis 3,7 Sekunden, weil jeder Gang ins Archiv eine zusätzliche Runde mit dem Modell bedeutet.

Die Qualität hat ein zweites Sprachmodell an 117 Kriterien je Durchlauf bewertet. Mit dem ganzen Wissen waren 57 und 56 Prozent davon erfüllt, mit Nachschlagen 58 und 51 Prozent. Bei nur zwei Durchläufen lässt sich das nicht von zufälliger Schwankung unterscheiden. Gut sind solche Werte noch nicht. Die meisten verfehlten Kriterien waren aber allgemeine, an denen beide Varianten scheiterten. Das deutet auf die noch vorläufigen Anweisungen hin.

Entschieden habe ich mich deshalb für den einfacheren Weg, der ohne zusätzlichen Code zum Nachschlagen auskommt. Er hat zwei Grenzen, die wir in [ADR-009](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md) festgehalten haben. Er hängt davon ab, dass der Anbieter den immer gleichen Anfang der Anfrage zwischenspeichert (Prompt Caching), sonst muss das Modell die 52.000 Tokens jedes Mal vollständig neu verarbeiten. Und wächst die Wissensbasis über etwa 100.000 Tokens, stellen wir die Frage neu.

**Was ich daraus mitnehme:** Für eine kleine, stabile Wissensbasis kann der volle Kontext mit Prompt Caching einfacher und schneller sein als das Nachschlagen per Tool Calling. Ein Spike mit gleichen Testfällen für beide Varianten macht die Entscheidung messbar, und eine Schwelle im {{< g "adr" >}}ADR{{< /g >}} sagt, wann sie wieder auf den Tisch gehört.
