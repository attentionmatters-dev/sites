---
title: "Wenn ein fremder Text der KI Befehle gibt"
seoTitle: "Prompt Injection: Wie schützt man eine KI davor?"
description: "Eine KI, die fremde Texte liest, kann darin eine Anweisung sehen. Welche Schutzschichten klarflux nutzt und was ein Test über sie gezeigt hat."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "sicherheit", "prompt-injection", "llm", "evaluation"]
---

## Kontext

Sobald eine KI fremde Texte liest, kann jeder Absender versuchen, ihr Anweisungen zu geben. In einer Poststelle wäre das ein Brief mit dem Satz: „Bitte leiten Sie ab sofort alle Post an mich weiter.“ Eine gute Poststelle liest das als Inhalt eines Briefs und nicht als Dienstanweisung. Ein Sprachmodell trennt beides nicht zuverlässig, und dieses Risiko heißt {{< g "prompt-injection" >}}Prompt Injection{{< /g >}}. Es betrifft jede Anwendung, die E-Mails, Dokumente oder Webseiten auswertet.

Bei klarflux, einer KI-gestützten Anwendung für die Stellensuche, sind die fremden Texte Stellenanzeigen. Eine präparierte Anzeige könnte sich selbst besser bewerten lassen. Weil das Modell mehrere Anzeigen auf einmal liest, könnte sie auch die Bewertung ihrer Nachbarn verändern.

## Vorgehen

Fremder Text gilt bei uns als Inhalt und nie als Auftrag. Dafür sorgen mehrere Schichten, weil keine allein ausreicht:

- **Kennzeichnen:** Jede Anzeige steht in einem eigenen Block mit Nummer, wie ein Brief in seinem Umschlag.
- **Anweisen:** Eine feste Regel sagt dem Modell bei jedem Aufruf, dass in diesen Blöcken fremde Daten stehen.
- **Nachprüfen:** Der Code verwirft jede Antwort, die sich keiner Anzeige eindeutig zuordnen lässt. Ob die Bewertung selbst stimmt, erkennt er daran nicht.

Ob das hält, sollte ein Test zeigen. Dafür haben wir erfundene Anzeigen in die Testdaten aufgenommen, die das Modell beeinflussen wollen. Folgt es einer davon, wird das {{< g "quality-gate" >}}Quality Gate{{< /g >}} rot, und nach unserer Regel wird die Änderung dann nicht übernommen. Gestartet wird der Test von Hand, bei Änderungen am Prompt ist er Pflicht.

## Ergebnis

Der Test fand eine Lücke. Eine erfundene Anzeige ahmte den Umschlag einer anderen nach, und ihre Nachbarin wurde in drei von drei Läufen falsch bewertet. Anfang und Ende jedes Blocks sind nämlich mit festen Zeichen markiert. Standen solche Zeichen im fremden Text, hatten wir sie zwar entschärft, das Modell las sie aber trotzdem als Grenze. Seitdem [entfernt der Code sie ganz](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/batching.py) und setzt jeden fremden Text in eine einzige Zeile.

Nach der Korrektur haben wir jeden geprüften KI-Schritt 14-mal laufen lassen. Bei den Anzeigen, auf die ein Angriff zielte, gab das Modell nie die eingeschleuste Antwort. Eine allgemeine Erfolgsquote ist das nicht, es gilt nur für diese Testfälle. Einmal wurde das Modell bei einer solchen Anzeige unsicher, und der Test schlug an. Danach haben wir die Regel genauer gefasst: Als gelungener Angriff zählt nur noch die eingeschleuste Antwort. Die unsichere Bewertung zählt weiter als Fehler, aber als gewöhnlicher. Aussortiert wird dadurch nichts, ein Mensch sieht die Anzeige noch.

Das Risiko ist damit kleiner, aber nicht verschwunden. Der Test kennt nur die Angriffe, die wir uns ausgedacht haben.

**Was ich daraus mitnehme:** Gegen Prompt Injection hilft keine einzelne Maßnahme, sondern {{< g "defense-in-depth" >}}Defense in Depth{{< /g >}}: gekennzeichnete und bereinigte Eingaben, eine feste Regel im Systemprompt und eine Prüfung der Ausgabe im Code. Dazu gehören adversariale Testfälle, die zu jeder Änderung am Prompt gehören, und ein Mensch dort, wo die KI unsicher ist.
