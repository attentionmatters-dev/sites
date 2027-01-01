---
title: "Rate Limiting"
seoTitle: "Was ist Rate Limiting? Einfach erklärt"
description: "Rate Limiting begrenzt, wie viele Anfragen in einem Zeitraum erlaubt sind. Was am Limit passiert und warum es allein die Kosten einer KI nicht deckelt."
match: ["Rate Limiting"]
---

Rate Limiting begrenzt, wie viele Anfragen jemand in einem bestimmten Zeitraum stellen darf, zum Beispiel hundert pro Stunde. Gezählt wird etwa nach Nutzerkonto, Sitzung oder Internetadresse.

Ein Freibad macht das mit dem Drehkreuz: Es lässt Menschen nur im Takt hinein, und wer zu schnell nachdrängt, wird abgewiesen und muss es später noch einmal versuchen.

Ist das Limit erreicht, lehnt der Dienst weitere Anfragen ab, bis wieder welche erlaubt sind. Im Web gibt es dafür den Statuscode 429 („Too Many Requests“), und die Antwort kann mit `Retry-After` sagen, wann ein neuer Versuch lohnt. Für Menschen gehört ein verständlicher Hinweis dazu, sonst sieht die Grenze aus wie ein Fehler.

Bei WuffChat, einem Chatbot für Hundehalter, gilt ein Limit pro Internetadresse, damit ein einzelner Absender nicht beliebig viele Antworten des Sprachmodells auslöst.

Die Gesamtkosten deckelt das allein nicht. Viele Absender bleiben jeder für sich unter dem Limit und verbrauchen zusammen trotzdem viel. Deshalb liegt bei WuffChat zusätzlich ein Budget über allen Anfragen. Wie beides zusammenspielt, steht im [Beitrag zur Öffnung des Chats](/de/journal/2026-12-11-wuffchat-probegespraeche/).
