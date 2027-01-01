---
title: "Spike"
seoTitle: "Was ist ein Spike in der Softwareentwicklung?"
description: "Ein Spike ist ein kurzes, zeitlich begrenztes Experiment, das eine offene Frage klärt, bevor ein Team entscheidet, was es baut. Mit Beispiel aus WuffChat."
match: ["Spike"]
---

Ein Spike ist ein kurzes Experiment mit festem Zeitrahmen. Er klärt eine Frage, die offen ist, bevor ein Team entscheidet, was es baut, zum Beispiel ob ein Ansatz schnell genug ist. Das Ergebnis ist eine Erkenntnis, kein fertiges Produkt. Der Code darf danach weg.

Vor dem Bau eines Hauses bohrt ein Gutachter Probelöcher in den Boden. Ein Fundament ist das noch nicht, aber danach lässt sich besser entscheiden, welches gebraucht wird.

Bei WuffChat, einem Chatbot für Hundehalter, war die Frage, wie das Modell an sein Wissen kommt: Bekommt es alles auf einmal mit, oder schlägt es einzelne Einträge nach? Wir haben beides mit denselben Testgesprächen ausprobiert und uns dann entschieden. Wie das ausging, steht im [Beitrag zum Vergleich](/de/journal/2026-12-09-wuffchat-wissen-im-kontext/).

Ein Spike braucht eine Frage, einen Zeitrahmen und ein aufgeschriebenes Ergebnis, auch wenn die Antwort „so nicht“ lautet. Folgt daraus eine Architekturentscheidung, halte ich sie in einem {{< g "adr" >}}ADR{{< /g >}} fest.

Was der Prototyp im Spike kann, sagt wenig darüber, ob er im echten Betrieb besteht. Fehlerbehandlung, Sicherheit und Last sind darin meist nicht geprüft. Wer ihn übernehmen will, holt das vorher nach.
