---
title: "Ein Qualitätsstandard für alle Projekte"
seoTitle: "Qualitätsziele, die man bei KI-Agenten prüfen kann"
description: "„Gute Qualität“ kann ein KI-Agent nicht treffen und niemand prüfen. Wie aus einem Ziel ein Szenario, eine Messgröße und ein Schwellenwert werden."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
---

## Kontext

Ein Agent kann kein Ziel treffen, das nirgends steht. In meinen Projekten fruehlux, WuffChat und klarflux schreibt Claude den Code, und automatische Prüfungen kontrollieren jede Änderung. Ein Blick auf alle drei zeigte aber: Welche Eigenschaften am wichtigsten sind, stand in keinem der drei Projekte, und woran man sie erkennt, nur vereinzelt.

## Vorgehen

Ein Qualitätsziel braucht eine Messgröße und eine Stelle, an der sie geprüft wird. Beim Bauen heißt es auch nicht „die Treppe soll sicher sein“. Die Bauordnung nennt eine Last, die sie tragen muss, und jemand prüft das nach. So haben wir die Qualitätsziele aufgeschrieben ([ADR-0016](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0016-quality-baseline-across-projects.md)). Jedes besteht aus vier Teilen: einer Situation, einer Messgröße, einem Schwellenwert und der Stelle, an der geprüft wird.

Ein Beispiel aus WuffChat, meinem Chatbot für Hundehalter. Messgröße und Schwelle stammen aus [ADR-005](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md):

| Teil | Antwortqualität |
| --- | --- |
| Situation | Ein Halter beschreibt ein Verhalten, der Chatbot erklärt es aus Sicht des Hundes |
| Messgröße | Anteil der erfüllten Kriterien in einem {{< g "testset" >}}Testset{{< /g >}} |
| Schwelle | mindestens 85 %, und festgelegte Grenzfälle müssen ohne Ausnahme bestehen |
| Prüfung | Auswertung durch ein Sprachmodell mit Stichproben von mir, zu diesem Zeitpunkt noch nicht gebaut |

Die letzte Zeile ist Absicht. Ein Ziel ohne automatische Prüfung gilt ausdrücklich als Lücke und bleibt so sichtbar.

Jedes Projekt setzt eigene Ziele. Bei der Plattform fruehlux steht Sicherheit an erster Stelle, bei klarflux zählt, dass nichts Passendes verloren geht. Für alle drei verlangt die Entscheidung außerdem denselben Grundstock an Prüfungen, zum Beispiel auf bekannte Schwachstellen in fremder Software, die wir einbinden. Eingebaut ist er noch nicht überall. Eine fertige Vorlage für alle Projekte wäre sauberer gewesen, aber dafür ändern sich die Regeln noch zu oft.

## Ergebnis

fruehlux und WuffChat haben ihre Ziele noch am selben Tag bekommen, klarflux soll folgen. Mehrere davon sind noch als Lücke markiert, und einige Schwellenwerte sind Vorschläge, die ich erst bestätigen muss. Der Preis sind mehr Dokumente, die aktuell bleiben müssen.

Auch wenn alle Werte erreicht sind, ist das keine Garantie für gute Software. Gemessen wird nur, was jemand vorher für wichtig gehalten hat.

**Was ich daraus mitnehme:** Aus einem Qualitätsziel wird erst mit Szenario, Messgröße und Schwellenwert etwas, woran sich KI-Agenten und Menschen gleichermaßen messen lassen (Quality Attribute Scenario). Dazu gehört die Stelle, an der geprüft wird, und wo sie fehlt, steht das offen dabei.
