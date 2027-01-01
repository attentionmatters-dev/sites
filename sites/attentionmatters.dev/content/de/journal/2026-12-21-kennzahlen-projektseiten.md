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

- **Erreichbarkeit:** der Anteil der erfolgreichen Prüfungen je Adresse in den letzten 30 Tagen. Erfolgreich heißt, dass die Adresse von außen über HTTPS mit gültigem Zertifikat antwortet. Das Ziel sind 99 Prozent. Liegt der Wert darunter, ist zu klären, was den Betrieb stört. Gemessen wird erst seit dem 20. Dezember, das Fenster ist also noch kaum gefüllt.
- **Zeit bis live** (Lead Time for Changes): wie lange es im Durchschnitt von der Änderung im Hauptzweig der Anwendung bis zur Freigabe ihrer Auslieferung dauert. Das ist eine Annäherung an die gleichnamige Kennzahl im DORA-Report, einer jährlichen Studie zur Leistung von Softwareteams, und nicht die ganze Strecke bis in den Betrieb. Wird die Zahl deutlich größer, ist die Auslieferung der erste Ort zum Nachsehen.

Bei WuffChat soll es die Qualität der Antworten werden: der Anteil der erfüllten Kriterien aus einer wöchentlichen {{< g "evaluation" >}}Evaluation{{< /g >}} mit festen Testszenarien, nicht aus echten Gesprächen. Das Ziel sind 85 Prozent, darunter soll es einen Alarm geben. Beides ist am 21. Dezember geplant und noch nicht gebaut. Dazu kommen Prüfungen mit Ja oder Nein, zum Beispiel, ob der Chatbot in den Tests riskante Ratschläge gibt. Das ist ein Testergebnis, keine Garantie.

[Alles andere bleibt in der Werkstatt](https://github.com/attentionmatters-dev/fruehlux/pull/159), zum Beispiel Auslastung und Fehlerraten. Diese Werte helfen beim Suchen nach einer Ursache, nicht beim Einschätzen von außen.

## Ergebnis

Die Projektseiten haben jetzt einen Bereich *Leistung*, in dem diese Zahlen stehen sollen, sobald sie gemessen sind. Eine erste Auswertung ergab für fruehlux im Durchschnitt rund 79 Minuten von der Änderung bis zur Freigabe der Auslieferung, gerechnet über die 30 Tage davor. Der DORA-Report 2024 nennt für seine stärkste Gruppe weniger als einen Tag. Unsere Zahl liegt darunter, eine Einstufung ist das aber nicht: Der Report bildet seine Gruppen aus vier Kennzahlen und misst die ganze Strecke.

Zu viel sollte man daraus nicht ablesen. Hier arbeitet eine Person mit KI an kleinen Anwendungen, und das ist mit einem Softwareteam nur bedingt vergleichbar. Außerdem fehlen die Zeit vor der Übernahme und die letzten Minuten, bis die neue Version antwortet.

**Was ich daraus mitnehme:** Eine öffentliche Kennzahl braucht eine Entscheidung, die an ihr hängt, einen Bezugszeitraum und einen Vergleichswert. Outcome-KPIs wie Verfügbarkeit, Lead Time for Changes oder Antwortqualität gehören nach vorn, technische Metriken ins Monitoring. Und neben einen Benchmark gehört der Hinweis, wofür der Vergleich taugt und wofür nicht.
