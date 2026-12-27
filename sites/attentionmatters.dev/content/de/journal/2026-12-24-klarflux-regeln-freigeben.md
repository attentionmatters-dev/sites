---
title: "Wer entscheidet, was die KI mir nicht mehr zeigt?"
seoTitle: "Human in the Loop: Wer gibt die Regeln einer KI frei?"
description: "Darf eine KI aus einer Ablehnung selbst eine Regel machen? Bei klarflux haben wir anders entschieden: Regeln brauchen eine Freigabe (Human in the Loop)."
date: 2026-12-24
publishDate: 2026-12-30T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "human-in-the-loop", "llm", "feedback", "regeln"]
---

## Kontext

Eine KI, die Vorschläge vorsortiert, könnte aus jeder Ablehnung lernen. Wenn jemand heute einen Vorschlag ablehnt, soll sie dann morgen alle ähnlichen Vorschläge weglassen? Dafür müsste sie wissen, warum er abgelehnt wurde.

Angenommen, ein Restaurant würde so arbeiten: Ich lasse einmal den Fisch zurückgehen, und beim nächsten Besuch steht keiner mehr auf meiner Karte. Vielleicht war mir nur die Soße zu salzig. Gesagt hat mir niemand etwas, und der Karte sehe ich nicht an, was fehlt.

Bei der Entwicklung von klarflux, einer Software, die Stellenanzeigen vorsortiert, mussten wir diese Frage früh beantworten. Dort bestimmen Regeln mit, welche Anzeigen ein Nutzer überhaupt zu sehen bekommt.

## Vorgehen

Im November haben wir dafür eine [Architekturentscheidung](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) getroffen: Aus Rückmeldungen dürfen Vorschläge für Regeln entstehen, in Kraft treten sie aber erst, wenn der Nutzer sie freigibt. Eine einzelne Ablehnung ist also noch keine Regel. Das ist eine Form von {{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}: Ein Mensch entscheidet an einer festgelegten Stelle mit.

Die bequemere Variante wäre gewesen, Regeln automatisch zu übernehmen und später zu korrigieren. Wir haben sie verworfen, weil sich die Auswahl dabei unbemerkt verengen kann. Korrigieren lässt sich schließlich nur, was jemandem auffällt.

Auch eine freigegebene Regel kann zu viel ausschließen. Deshalb sieht die Entscheidung zwei Sicherungen vor: Ein kleiner, gekennzeichneter Teil der Vorschläge soll außerhalb der geltenden Regeln liegen. Und wenn die Zahl der Vorschläge deutlich sinkt, soll klarflux warnen und die Regeln nennen, die am meisten ausschließen.

## Ergebnis

Nach dieser Entscheidung bestimmt der Nutzer, welche Regeln gelten, und er soll sie jederzeit nachlesen können. Dafür lernt klarflux langsamer, weil jede neue Regel auf eine Freigabe warten muss. Diesen Preis haben wir bewusst in Kauf genommen.

Ob die Auswahl dadurch besser wird, ist damit noch nicht gesagt. Die Freigabe soll nur verhindern, dass eine Regel gilt, von der der Nutzer nichts weiß.

**Was ich daraus mitnehme:** Feedback zu einem einzelnen Vorschlag und eine Regel für alle künftigen sind zwei verschiedene Entscheidungen. Human in the Loop heißt für mich nicht, jedes Ergebnis zu prüfen. Ein Mensch gibt die Regel frei, und angewendet wird sie danach automatisch.
