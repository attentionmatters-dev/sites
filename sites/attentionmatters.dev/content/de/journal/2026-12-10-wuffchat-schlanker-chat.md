---
title: "Ein Chat ohne Framework"
seoTitle: "Chat-Oberfläche: Braucht es dafür ein Framework?"
description: "Wie viel Technik braucht eine Chat-Oberfläche? Bei WuffChat reichte eine statische Seite ohne Framework und Build. Wann das passt und wann nicht mehr."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
---

## Kontext

Wie viel Technik eine Oberfläche braucht, hängt davon ab, was sie können muss. Die von WuffChat, einem Chatbot für Hundehalter, muss wenig: eine Nachricht schicken, eine Antwort anzeigen und sagen, wenn etwas nicht geht.

Aus der alten Version gab es schon eine Oberfläche mit React, einem Framework, also einem fertigen Baukasten für Oberflächen. Sie war aber für einen anderen Ablauf gebaut und brachte einen Build-Schritt und eigene Abhängigkeiten mit, die jemand aktuell halten muss. Ich stand also vor der Wahl, sie umzubauen oder klein neu anzufangen.

## Vorgehen

Ich habe mich für den Neuanfang entschieden, so schlank wie möglich ([ADR-010](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)). Es ist wie beim Packen für eine Tageswanderung: Der große Rucksack ist nicht falsch, aber man trägt ihn den ganzen Weg, auch wenn nur die Brotdose drin ist.

Entschieden ist eine statische Seite aus HTML, CSS und einfachem JavaScript. Was im Repository liegt, geht unverändert an den Browser, es wird nichts übersetzt oder zusammengebaut. Ausgeliefert wird die Seite vom selben Programm, das auch die Nachrichten annimmt. Damit entfällt eine zweite Auslieferung, und Seite und Schnittstelle haben denselben Origin, also dasselbe Protokoll, denselben Host und denselben Port.

Das macht auch eine Schutzregel einfach. Eine {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} sagt dem Browser, woher er Inhalte laden darf, und hier genügt der eigene Origin. Antworten des Modells erscheinen als reiner Text und nicht als HTML, und den Gesprächsverlauf verwaltet der Server, der Browser merkt sich nur eine Kennung.

## Ergebnis

*Nachtrag vom 11. Dezember:* Die Entscheidung fiel am 10. Dezember, am Tag darauf war die Oberfläche fertig. Entstanden ist eine Seite mit hellem und dunklem Modus, die auch in der Breite eines Smartphones funktioniert. Automatische Tests prüfen unter anderem, dass das Skript nur die eigene Schnittstelle anspricht und dass die ausgelieferten Dateien keine Muster von Schlüsseln enthalten. Wie die Seite aussieht und sich bedienen lässt, prüfen wir von Hand im Browser.

Die Grenze steht in der Entscheidung gleich mit drin: Nachrichtenliste, Eingabe und Hinweise gehen so gut, für mehr braucht es eine neue Entscheidung. Ein Anlass wären zum Beispiel mehrere Ansichten, die denselben Stand zeigen müssen, denn dafür bringt ein Framework vieles mit, was wir sonst selbst bauen müssten.

**Was ich daraus mitnehme:** Für eine Oberfläche mit einer Ansicht und einer Schnittstelle kann Vanilla JavaScript ohne Build-Schritt genügen, und es entfällt eine Frontend-Toolchain, die Pflege braucht. Kommen Seite und API vom selben Origin, sind keine CORS-Freigaben nötig. Den Punkt, an dem die schlanke Lösung nicht mehr reicht, schreibe ich am besten schon in die Entscheidung.
