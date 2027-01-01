---
title: "Defense in Depth"
seoTitle: "Was ist Defense in Depth? Sicherheit in Schichten"
description: "Defense in Depth heißt: mehrere Schutzschichten, damit der Schaden begrenzt bleibt, wenn eine versagt. Einfach erklärt, mit einem Beispiel aus WuffChat."
match: ["Defense in Depth"]
---

Defense in Depth heißt, sich nicht auf eine einzige Schutzmaßnahme zu verlassen, sondern mehrere hintereinander zu setzen. Versagt eine, soll die nächste den Schaden begrenzen.

Eine Burg hatte deshalb Graben, Mauer, Tor und Turm. Wer den Graben überwand, stand vor der Mauer, und wer durch das Tor kam, war noch lange nicht im Turm.

Bei WuffChat, meinem öffentlichen Chatbot für Hundehalter, könnte zum Beispiel jemand massenhaft Anfragen schicken. {{< g "rate-limiting" >}}Rate Limiting{{< /g >}} bremst das, und jeder Besucher hat nur eine begrenzte Zahl an Gesprächen. Kommt trotzdem zu viel durch, schließt ein Tagesbudget für alle Antworten den Chat bis zum nächsten Tag. Der Chat ist dann zwar nicht erreichbar, aber der Schaden bleibt begrenzt.

Wichtig ist, dass die Schichten nicht alle aus demselben Grund versagen. Das Tagesbudget zählt deshalb alle Antworten zusammen, egal, von wem die Anfragen kommen. Eine Garantie sind auch viele Schichten nicht. Sie machen einen Schaden nur unwahrscheinlicher und kleiner.

Ein weiteres Beispiel ist der Schutz vor Anweisungen in fremden Texten: [Wenn ein fremder Text der KI Befehle gibt](/de/journal/2026-12-09-klarflux-fremde-daten/).
