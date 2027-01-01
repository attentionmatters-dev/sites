---
title: "Content Security Policy"
seoTitle: "Was ist eine Content Security Policy (CSP)?"
description: "Eine Content Security Policy (CSP) sagt dem Browser, von wo eine Webseite Skripte, Bilder und Stile laden darf. Was sie verhindert und was nicht."
match: ["Content Security Policy"]
---

Eine Content Security Policy, kurz CSP, ist eine Regel, die eine Website dem Browser als HTTP-Header mitgibt. Sie legt fest, von welchen Adressen die Seite Skripte, Bilder, Gestaltungsvorgaben (CSS) und andere Inhalte laden darf. Was die Regel nicht erlaubt, blockiert der Browser, auch wenn es im Quelltext der Seite steht.

Das ist wie eine Gästeliste am Eingang einer Veranstaltung. Wer nicht draufsteht, kommt nicht hinein, egal wie überzeugend er auftritt.

Diese Website erlaubt zum Beispiel nur Inhalte von ihrer eigenen Adresse. Baut jemand versehentlich eine Schriftart oder ein Skript von einem fremden Server ein, lädt der Browser beides nicht. Auch Skripte, die jemand direkt in den Quelltext einschleust, führt der Browser bei dieser Regel nicht aus.

Eine CSP ersetzt aber keine sorgfältig gebaute Seite. Sie verhindert nicht, dass fremder Code in eine Seite gerät, und eine zu großzügige Regel schützt kaum. Deshalb ist sie nur eine zusätzliche Schicht.

Bei WuffChat, meinem öffentlichen Chatbot, sind es zwei: Die Chatseite zeigt die Texte der Besucher und die Antworten des Sprachmodells gar nicht erst als Code an, sondern als reinen Text. Dahinter liegt eine eigene CSP, falls das einmal nicht greift. Wie beides zusammenspielt, zeigt der Beitrag [Wie findet man die Schwachstellen im eigenen System?](/de/journal/2026-12-20-bedrohungsmodelle/)
