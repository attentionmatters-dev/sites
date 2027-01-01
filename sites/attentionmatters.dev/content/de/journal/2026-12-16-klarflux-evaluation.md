---
title: "Messen, was klarflux nicht zeigt"
seoTitle: "Recall messen: Wie findet man, was eine KI übersehen hat?"
description: "Wer nur die Auswahl einer KI prüft, sieht ihre Lücken nicht. Wie eine unabhängige Stichprobe hilft, den Recall zu prüfen, und zeigt, wo Lücken entstehen."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "stichprobe"]
---

## Kontext

Wer nur prüft, was eine KI ausgewählt hat, erfährt nichts über das, was ihr entgangen ist. Diese Seite der Qualität heißt {{< g "precision-und-recall" >}}Recall{{< /g >}}: der Anteil der passenden Treffer, die auch gefunden wurden. Bei klarflux, einer Software, die Stellenanzeigen sammelt und vorsortiert, sieht der Nutzer die Auswahl und kann sagen, ob sie passt. Eine Anzeige, die fälschlich aussortiert oder nie gefunden wurde, sieht er nicht und kann sie deshalb auch nicht vermissen.

Das ist wie bei einem Fischernetz: Der Fang zeigt, was im Netz hängen blieb. Was durch die Maschen geschlüpft oder am Netz vorbeigeschwommen ist, erfährt nur, wer auch an anderer Stelle nachsieht.

Unsere Tests helfen dabei nicht. Bei jeder Änderung an einem Prompt oder Modell laufen die KI-Schritte gegen [erfundene Anzeigen](https://github.com/attentionmatters-dev/klarflux/blob/main/CONTRIBUTING.md#evaluation), deren richtige Bewertung feststeht. Das schützt vor Rückschritten, sagt aber nichts darüber, was auf dem echten Stellenmarkt fehlt.

## Vorgehen

Deshalb haben wir eine [Recall-Probe](https://github.com/attentionmatters-dev/klarflux/pull/286) gebaut. Sie braucht einen Vergleich, der nicht aus klarflux selbst stammt: Claude sucht in einer eigenen Sitzung auf festgelegten Jobbörsen und mit festgelegten Suchen nach offenen Anzeigen, die passen würden. Welche das sind, gibt der Nutzer frei, und die Liste ändert sich nur mit seiner Zustimmung, damit sich die Proben vergleichen lassen.

Den Abgleich übernimmt danach Code. Er prüft, ob klarflux die Anzeige kennt, und hält zu jeder Lücke fest, wo sie entstanden ist. Entweder hat ein eigener Schritt sie aussortiert, zum Beispiel die Regel für Titel oder die Prüfung des Orts, oder sie ist nie bei klarflux angekommen. Davon hängt ab, was zu tun ist: Im ersten Fall prüfen wir den Filter, im zweiten die Quelle. Fehlt sie ganz, oder hat sie nur nicht geliefert?

## Ergebnis

Mit diesem Schritt steht der Aufbau, ein Messergebnis noch nicht. Für jede Lücke sehen wir, ob klarflux die Anzeige aussortiert hat oder ob sie gar nicht angekommen ist. Warum sie fehlt, müssen wir im zweiten Fall noch prüfen. Wie hoch der Recall von klarflux ist, wissen wir damit nicht, denn die Probe zählt Funde und berechnet keinen Anteil.

Vollständig ist auch sie nicht. Sie findet nur, was auf den festgelegten Seiten steht und was Claude als passend erkennt.

**Was ich daraus mitnehme:** Precision lässt sich an der Auswahl selbst prüfen. Für den Recall braucht es eine unabhängige Referenz, also eine Stichprobe, die nicht durch denselben Filter gelaufen ist. Nützlich wird sie, wenn zu jeder Lücke auch klar ist, wo sie entstanden ist.
