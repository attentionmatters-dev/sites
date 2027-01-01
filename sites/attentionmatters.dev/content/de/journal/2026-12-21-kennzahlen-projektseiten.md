---
title: "Welche Kennzahlen gehören auf eine Projektseite?"
seoTitle: "KPIs für Software: wenige Kennzahlen, die etwas zeigen"
description: "Aus Dutzenden Messwerten die wenigen auswählen, die zeigen, ob eine Anwendung gut läuft: Welche Entscheidung hängt daran, und welcher Zeitraum gilt?"
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
---

## Kontext

Seit die Überwachung läuft, gibt es zu meinen Projekten Dutzende Messwerte: Speicher, Antwortzeiten, Fehlerraten, Auslieferungen. Auf die Projektseiten dieser Website sollten nur wenige davon, als KPIs, also Kennzahlen, an denen man den Erfolg misst. Zeigt man alle, liest niemand mehr etwas heraus.

Ein Auto löst dasselbe Problem. Auf dem Armaturenbrett stehen Tempo, Tankfüllung und ein paar Warnleuchten. Die vielen anderen Werte aus dem Steuergerät liest die Werkstatt aus.

## Vorgehen

Nach vorn kommt eine Zahl nur, wenn sie etwas darüber sagt, was beim Nutzer ankommt, und wenn sie eine Entscheidung auslösen kann. Dazu gehört immer, für welchen Zeitraum sie gilt und womit man sie vergleicht.

Bei fruehlux, meiner Cloud-Plattform, sind es zwei:

- **Erreichbarkeit:** der Anteil der Prüfungen in den letzten 30 Tagen, bei denen die Seiten geantwortet haben. Gemessen wird erst seit dem 20. Dezember. Das Ziel sind 99 Prozent. Liegt der Wert darunter, ist zu klären, was den Betrieb stört.
- **Zeit bis live** (Lead Time for Changes): wie lange es im Durchschnitt dauert, bis eine fertig geprüfte und übernommene Änderung ausgeliefert ist. Zum Vergleich dienen die Stufen aus dem DORA-Report, einer jährlichen Studie zur Leistung von Softwareteams. Wird die Zahl deutlich größer, ist die Auslieferung der erste Ort zum Nachsehen.

Bei WuffChat ist es die Qualität der Antworten: der Anteil der erfüllten Kriterien aus einer wöchentlichen {{< g "evaluation" >}}Evaluation{{< /g >}}. Das Ziel sind 85 Prozent, darunter soll es einen Alarm geben. Dazu kommen Prüfungen mit Ja oder Nein, zum Beispiel, dass der Chatbot keine riskanten Ratschläge gibt.

[Alles andere bleibt in der Werkstatt](https://github.com/attentionmatters-dev/fruehlux/pull/159), zum Beispiel Auslastung und Fehlerraten. Diese Werte sind nicht unwichtig, aber sie helfen beim Suchen nach einer Ursache und nicht beim Einschätzen von außen.

## Ergebnis

Die Projektseiten haben jetzt einen Bereich *Leistung*, in dem diese Zahlen stehen sollen, sobald sie gemessen sind. Eine erste Auswertung ergab für fruehlux im Durchschnitt rund 79 Minuten, bis eine Änderung ausgeliefert war, gerechnet über 30 Tage. Nach dem DORA-Report 2024 ist das bei dieser einen Kennzahl die höchste Stufe, für die weniger als ein Tag genügt.

Zu viel sollte man daraus nicht ablesen. Hier arbeitet eine Person mit KI an kleinen Anwendungen, und das ist mit einem Softwareteam nur bedingt vergleichbar. Außerdem beginnt die Messung erst, wenn eine Änderung übernommen ist, und endet, wenn die Auslieferung freigegeben ist. Die Zeit davor und die letzten Minuten, bis die neue Version antwortet, fehlen. Und die Zahlen werden nur einmal am Tag aktualisiert, was für einen Trend reicht.

**Was ich daraus mitnehme:** Eine öffentliche Kennzahl braucht eine Entscheidung, die an ihr hängt, einen Bezugszeitraum und einen Vergleichswert. Outcome-KPIs wie Verfügbarkeit, Lead Time for Changes oder Antwortqualität gehören nach vorn, technische Metriken ins Monitoring. Und neben einen Benchmark gehört der Hinweis, wofür der Vergleich taugt und wofür nicht.
