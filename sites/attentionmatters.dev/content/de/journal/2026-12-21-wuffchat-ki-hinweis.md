---
title: "Woran erkennt man, dass man mit einer KI spricht?"
seoTitle: "KI-Hinweis nach dem EU AI Act: Test und Monitoring"
description: "Der EU AI Act verlangt Transparenz bei Chatbots. Wie WuffChat seinen KI-Hinweis vor der Auslieferung testet und im Betrieb jede Minute prüft."
date: 2026-12-21
publishDate: 2026-12-23T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "eu-ai-act", "transparenz", "monitoring", "prometheus", "synthetic-monitoring"]
---

## Kontext

Wer mit einem Chatbot spricht, soll wissen, dass dort kein Mensch antwortet. Um diese Transparenz geht es auch in Art. 50 des EU AI Act, und das war der Anlass, den Hinweis technisch abzusichern. Bei WuffChat, meinem Chatbot für Hundehalter, ist mir das besonders wichtig, weil dort Balu antwortet, ein Hund, der aus seiner eigenen Sicht erzählt.

Den Hinweis einmal einzubauen ist leicht. Er kann aber mit der nächsten Änderung an der Seite wieder verschwinden, ohne dass es jemand merkt. Es ist wie mit dem Schild am Notausgang: Jemand muss regelmäßig nachsehen, ob es noch hängt.

## Vorgehen

Der Hinweis steht über dem Gespräch, noch vor der ersten Nachricht: „Balu ist eine KI und kein Mensch. Seine Antworten ersetzen keinen Besuch beim Tierarzt.“ Den Wortlaut habe ich freigegeben. Nachgesehen wird an zwei Stellen.

Vor der Auslieferung prüft ein Test, dass die Seite den Satz „Balu ist eine KI“ enthält und dass er vor dem Chatbereich kommt. Im Betrieb ruft [eine Probe](https://github.com/attentionmatters-dev/fruehlux/blob/main/monitoring/blackbox/blackbox.yml) die echte Seite von außen auf und sucht denselben Satz. Fehlt er 30 Minuten lang, bekomme ich einen Alarm auf das Handy. Diese Art der Überwachung heißt Synthetic Monitoring: Ein Programm schaut nach, was ein Besucher bekäme.

Die erste Fassung der Probe hatte einen Fehler. Sie lief alle 15 Minuten, aber Prometheus, das die Ergebnisse speichert, betrachtet einen Messwert in der hier genutzten Standardeinstellung nach fünf Minuten als veraltet. Zwischen zwei Rundgängen sah es also so aus, als hätte niemand nachgesehen. Und weil fehlende Daten absichtlich als Problem gelten, hätte der Alarm kommen können, obwohl das Schild hing. Seitdem läuft die Probe jede Minute.

## Ergebnis

Der Test soll verhindern, dass eine Änderung den Hinweis entfernt. Die Probe soll es melden, wenn er auf der echten Seite trotzdem fehlt. Sie lädt nur die Seite und beginnt kein Gespräch.

Beide Prüfungen suchen einen Satz im Quelltext der Seite. Ob er gut lesbar ist und ob Besucher ihn wahrnehmen, erkennen sie nicht, das muss ein Mensch ansehen. Und ob eine Anwendung alle Pflichten aus dem AI Act erfüllt, beantworten sie erst recht nicht.

**Was ich daraus mitnehme:** Eine Anforderung wie die Transparenz bleibt eher erfüllt, wenn sie automatisch geprüft wird, vor der Auslieferung als Test und im Betrieb als Synthetic Monitoring. Wertet eine Alarmregel fehlende Daten als Fehler, muss die Probe häufiger laufen, als Prometheus einen Messwert in der eigenen Einstellung für aktuell hält.
