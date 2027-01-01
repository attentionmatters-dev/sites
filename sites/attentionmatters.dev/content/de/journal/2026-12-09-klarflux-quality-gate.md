---
title: "Dreimal wiegen statt einmal"
seoTitle: "KI testen, die nicht jedes Mal gleich antwortet"
description: "Ein Sprachmodell antwortet nicht jedes Mal gleich. Wie eine Evaluation mit mehreren Läufen als Quality Gate Schwankung von Rückschritten trennt."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
---

## Kontext

Ein Test, der rot wird, obwohl niemand etwas geändert hat, sagt über eine Änderung nichts mehr aus. Genau das passierte bei klarflux, einer Software, die Stellenanzeigen sammelt und mit KI vorsortiert. Ihre KI-Schritte werden gegen erfundene Anzeigen geprüft, für die das richtige Ergebnis feststeht. Ein Schritt schätzt zum Beispiel ein, ob eine Stelle zum Nutzer passt.

Diese {{< g "evaluation" >}}Evaluation{{< /g >}} lief bisher einmal und verglich das Ergebnis mit einer festen Grenze von 80 Prozent. An zwei Tagen war sie rot, obwohl der Code unverändert war: Einmal fehlten zwei Antworten, einmal war eine Antwort abgeschnitten. Dazu kommt, dass ein Sprachmodell nicht jedes Mal gleich antwortet, und wie stark das schwankt, wussten wir nicht. Es war wie bei einer Personenwaage, die jedes Mal etwas anderes zeigt: Wer nur einmal wiegt, erschrickt mitunter ohne Grund.

Ohne verlässliches Signal konnten wir Änderungen an den KI-Schritten nicht beurteilen. Der Schutz vor manipulierten Anzeigen zum Beispiel musste deshalb warten.

## Vorgehen

Zuerst haben wir [gemessen, wie stark die Ergebnisse schwanken](https://github.com/attentionmatters-dev/klarflux/pull/259). Jeder der vier KI-Schritte lief zehn- bis fünfzehnmal, ohne dass wir etwas änderten. Die Einschätzung, ob eine Stelle passt, traf in 15 Läufen mal 12, mal 13 und mal 14 von 15 Fällen richtig. Daneben lagen immer dieselben wenigen Grenzfälle.

Darauf baut das neue {{< g "quality-gate" >}}Quality Gate{{< /g >}} auf, also die Prüfung, die eine Änderung bestehen muss, und zwar wie beim Wiegen: mehrmals messen und den mittleren Wert nehmen. Jeder Schritt läuft dreimal. Der mittlere Lauf, der Median, muss mindestens so gut sein wie der schlechteste Lauf aus der Messung, hier also 12 von 15. Das entspricht zufällig den alten 80 Prozent, ist jetzt aber gemessen, und andere Schritte liegen höher. Liegt ein einzelner Lauf darunter, gilt das als Schwankung. Liegt der mittlere darunter, ist es wahrscheinlich ein Rückschritt.

Zwei Fehler gleicht kein Durchschnitt aus: wenn eine passende Stelle aussortiert wird oder die KI einen Ausschlussgrund erkennt, den es nicht gibt. Beides würde dem Nutzer eine gute Stelle verbergen, deshalb fällt die Prüfung dann in jedem Fall durch. Auch eine Antwort, die nach einmaligem Nachfragen noch fehlt, lässt sie durchfallen. Sie zählt aber getrennt von falschen Antworten, weil dahinter ein technischer Fehler stecken kann.

## Ergebnis

In zwei Kontrollläufen ohne Änderung blieb die Prüfung grün. Die Zusammenfassung zeigt jetzt auch, welche Fälle schwanken, und die wartende Änderung ließ sich danach beurteilen.

Eine Grenze bleibt: 6 bis 17 Fälle je Schritt sind wenig, und kleine Verschlechterungen können in der normalen Schwankung untergehen. Die Prüfung schützt vor deutlichen Rückschritten. Wie gut klarflux bei echten Anzeigen ist, zeigt sie nicht.

**Was ich daraus mitnehme:** Ausgaben eines Sprachmodells sind nicht deterministisch, deshalb ist ein einzelner Lauf gegen eine feste Schwelle kein verlässlicher Test. Aus einem solchen Flaky Test wird ein belastbares Quality Gate durch eine gemessene Baseline der normalen Streuung, den Median über mehrere Läufe und Fehlerklassen, die unabhängig von jeder Quote durchfallen.
