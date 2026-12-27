---
title: "Wer entscheidet, was die KI mir nicht mehr zeigt?"
seoTitle: "Human in the Loop: Wer gibt die Regeln einer KI frei?"
description: "Darf eine KI aus einer Ablehnung selbst eine Regel machen? Bei klarflux gilt ein Ausschlusskriterium erst nach meiner Freigabe: Human in the Loop."
date: 2026-12-24
publishDate: 2026-12-30T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "human-in-the-loop", "llm", "feedback", "regeln"]
---

## Kontext

Eine KI, die für mich vorsortiert, könnte aus jeder Ablehnung lernen. Wenn ich heute einen Vorschlag ablehne, soll sie mir dann morgen alle ähnlichen Vorschläge vorenthalten? Dafür müsste sie wissen, warum ich ihn abgelehnt habe.

Angenommen, ein Restaurant würde so arbeiten: Ich lasse einmal den Fisch zurückgehen, und beim nächsten Besuch steht keiner mehr auf meiner Karte. Vielleicht war mir nur die Soße zu salzig. Gesagt hat mir niemand etwas, und der Karte sehe ich nicht an, was fehlt.

Bei klarflux, meiner Anwendung für die Stellensuche, mussten wir diese Frage früh beantworten. Dort bestimmen Regeln mit, welche Stellenanzeigen ich überhaupt zu sehen bekomme.

## Vorgehen

Eine Ablehnung gilt bei klarflux für eine einzelne Stelle und ist noch keine Regel. Aus meinen Rückmeldungen dürfen zwar Vorschläge für Regeln entstehen, in Kraft treten sie aber erst, wenn ich sie freigebe. Das ist eine Form von {{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}: Ein Mensch entscheidet an einer festgelegten Stelle mit.

Die bequemere Variante wäre gewesen, Regeln automatisch zu übernehmen und später zu korrigieren. Wir haben sie [verworfen](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md), weil sich die Suche dabei unbemerkt verengen kann. Korrigieren kann ich schließlich nur, was mir auffällt.

Ein Beispiel ist die Liste meiner Ausschlusskriterien, etwa zum Reiseanteil. Es zählen nur die Kriterien, die ich freigegeben habe. Den Abgleich erledigt klarflux danach ohne mich: Ein Sprachmodell liest aus der Anzeige heraus, was dort steht, und normaler Code vergleicht diese Angaben mit meinen Kriterien. Daneben schätzt die KI ein, ob eine Rolle zu meinem Suchprofil passt, und auch dieses Profil habe ich freigegeben.

## Ergebnis

Widerspricht eine Anzeige einem Kriterium, kommt die Stelle nicht auf meine Auswahlliste. Sie steht dann mit dem Grund in einer [eigenen Liste](https://github.com/attentionmatters-dev/klarflux/pull/258). Ich muss also nicht jede Stelle selbst prüfen und kann trotzdem nachsehen, warum eine fehlt. Was ich zuletzt ausdrücklich behalten wollte, wird nicht aussortiert.

Dafür lernt klarflux langsamer. Wie viel Arbeit mir ein automatischer Filter erspart hätte, haben wir am 24. Dezember [mit meinen früheren Entscheidungen über Stellenanzeigen durchgespielt](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/research/spikes/0016-learning-from-dismissal-reasons.md). Alle getesteten Verfahren, die mir spürbar Arbeit abgenommen hätten, hätten auch Stellen aussortiert, die ich behalten wollte. Deshalb wird aus meinen Ablehnungen weiterhin keine Regel, die ohne meine Freigabe gilt.

**Was ich daraus mitnehme:** Feedback zu einem einzelnen Vorschlag und eine Regel für alle künftigen sind zwei verschiedene Entscheidungen. Human in the Loop heißt für mich nicht, jedes Ergebnis zu prüfen. Ein Mensch gibt die Regel frei, die Prüfung danach kann automatisch laufen, und ein Protokoll zeigt, welche Regel gegriffen hat.
