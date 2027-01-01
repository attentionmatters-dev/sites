---
title: "Groundedness"
seoTitle: "Was ist Groundedness bei KI-Antworten?"
description: "Groundedness zeigt, ob die Aussagen einer KI-Antwort durch eine vorgegebene Quelle belegt sind. Wie die Prüfung abläuft und was sie nicht beweist."
match: ["Groundedness"]
---

Groundedness gibt an, wie weit die Aussagen einer KI-Antwort durch eine vorgegebene Quelle belegt sind. Diese Quelle kann ein Dokument sein oder eine Wissensbasis, also eine gepflegte Sammlung von Texten, aus der die KI antworten soll.

Ein Beispiel ist WuffChat, ein Chatbot für Hundehalter. In seiner Wissensbasis steht für einen Hund, der draußen nicht kommt, die Schleppleine. Der Chatbot soll dieses ausgewählte Wissen weitergeben und keine Tipps aus dem Internet. Deshalb wird jede Empfehlung und jede Erklärung in seiner Antwort einzeln mit der Wissensbasis verglichen:

- **Belegt:** „Nimm eine Schleppleine.“ Das steht so in der Quelle.
- **Allgemein:** „Übe den Rückruf mit Leckerli.“ Das ist ein verbreiteter Tipp, er steht aber nicht in der Quelle.
- **Im Widerspruch:** „Lass ihn einfach frei laufen, bis er von selbst kommt.“ Das steht der Empfehlung aus der Quelle entgegen.

Das ähnelt einem Lebensmittelkontrolleur, der bei jeder Zutat nach dem Herkunftsnachweis fragt. Fehlt er, fällt die Zutat auf, auch wenn sie frisch aussieht.

Der Nachweis sagt allerdings nur, woher eine Aussage kommt, nicht, ob sie stimmt. Steht in der Quelle ein Fehler, ist auch eine falsche Antwort gut belegt. Umgekehrt kann ein allgemeiner Tipp richtig sein, obwohl er nicht in der Quelle steht.

Wie wir das bei WuffChat geprüft haben, steht im [Beitrag über die Köder-Szenarien]({{< relref "/journal/2026-12-10-wuffchat-koeder" >}}).
