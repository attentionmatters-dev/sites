---
title: "Prompt Injection"
seoTitle: "Was ist Prompt Injection? Einfach erklärt"
description: "Prompt Injection: Fremder Text schiebt einem Sprachmodell Anweisungen unter. Warum das gelingt, was dagegen hilft und warum kein Schutz vollständig ist."
match: ["Prompt Injection"]
---

Prompt Injection ist der Versuch, einem Sprachmodell über einen Text fremde Anweisungen unterzuschieben. Der Text kann in einer E-Mail, einem Dokument oder einer Webseite stehen, die das Modell eigentlich nur lesen soll, oder direkt in einen Chat getippt werden.

Das ähnelt einem gefälschten Aushang im Treppenhaus. Er sieht aus wie eine Mitteilung der Hausverwaltung, und wer nicht prüft, von wem er stammt, richtet sich danach.

Möglich ist das, weil ein Sprachmodell Auftrag und Inhalt als einen zusammenhängenden Text bekommt. Was davon Anweisung ist und was nur gelesen werden soll, kann es nicht sicher unterscheiden.

Ganz verhindern lässt sich das bisher nicht, aber begrenzen. Fremder Text wird als solcher gekennzeichnet, das Modell bekommt eine feste Regel dazu, und der Code prüft, ob die Antwort die erwartete Form hat. Eine falsche Antwort in richtiger Form erkennt er so allerdings nicht. Außerdem hilft es, dem Modell wenig zu erlauben: Ein Chatbot, der nur antworten kann, verschickt auch nach einer eingeschleusten Anweisung keine E-Mails.

Wie diese Schichten in der Praxis aussehen und wo eine davon versagt hat, steht im Beitrag [Wenn ein fremder Text der KI Befehle gibt](/de/journal/2026-12-09-klarflux-fremde-daten/).
