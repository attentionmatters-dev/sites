---
title: "Defense in Depth"
seoTitle: "Was ist Defense in Depth? Sicherheit in Schichten"
description: "Defense in Depth heißt: mehrere Schutzschichten, damit der Schaden begrenzt bleibt, wenn eine versagt. Einfach erklärt, mit einem Beispiel aus WuffChat."
match: ["Defense in Depth"]
---

Defense in Depth heißt, sich nicht auf eine einzige Schutzmaßnahme zu verlassen, sondern mehrere hintereinander zu setzen. Versagt eine, soll die nächste den Schaden begrenzen.

Eine Burg hatte deshalb Graben, Mauer, Tor und Turm. Wer den Graben überwand, stand vor der Mauer, und wer durch das Tor kam, war noch lange nicht im Turm.

Bei WuffChat, meinem öffentlichen Chatbot für Hundehalter, könnte zum Beispiel jemand massenhaft Anfragen schicken. {{< g "rate-limiting" >}}Rate Limiting{{< /g >}} bremst das, und jeder Besucher hat nur eine begrenzte Zahl an Gesprächen. Kommt trotzdem zu viel durch, greift ein Tagesbudget: Die Anwendung zählt den gemessenen oder geschätzten Verbrauch mit und ruft das Sprachmodell nicht mehr auf, sobald das Budget aufgebraucht ist. Der Preis dafür ist, dass der Chat dann bis zum nächsten Tag für alle zu ist.

Wichtig ist, dass die Schichten nicht alle aus demselben Grund versagen. Das Tagesbudget zählt deshalb alle Antworten zusammen, egal, von wem die Anfragen kommen. Eine Garantie sind auch viele Schichten nicht, weder gegen einen Schaden noch für die genaue Höhe der Rechnung. Sie senken nur das Risiko.

Ein weiteres Beispiel ist der Schutz vor Anweisungen in fremden Texten: [Wenn ein fremder Text der KI Befehle gibt](/de/journal/2026-12-09-klarflux-fremde-daten/).
