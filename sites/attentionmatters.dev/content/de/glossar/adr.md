---
title: "Architecture Decision Record (ADR)"
seoTitle: "Was ist ein Architecture Decision Record (ADR)?"
description: "Ein Architecture Decision Record (ADR) hält eine Architekturentscheidung mit Kontext, Alternativen und Folgen fest, auch wenn sie später abgelöst wird."
match: ["ADR", "ADRs"]
---

Ein Architecture Decision Record, kurz ADR, ist ein kurzes Dokument zu einer einzelnen Architekturentscheidung. Gemeint sind Entscheidungen, die den Aufbau eines Systems auf Dauer prägen, zum Beispiel welcher Dienst die Daten speichert. Darin steht, welche Lage es gab, welche Möglichkeiten zur Wahl standen, was entschieden wurde und welche Folgen das hat, auch die unangenehmen.

Man kann sich einen ADR wie das Protokoll einer Gemeinderatssitzung vorstellen. Wer Jahre später fragt, warum die Straße einspurig ist, findet dort nicht nur den Beschluss, sondern auch die Gründe.

Ein Vorschlag ist dabei noch keine Entscheidung. Deshalb trägt jeder ADR einen Status, zum Beispiel vorgeschlagen, angenommen oder abgelöst. In meinen Projekten gilt ein ADR erst als angenommen, wenn ich ihn freigegeben habe. Umgesetzt wird erst danach.

Ein angenommener ADR wird inhaltlich nicht mehr umgeschrieben. Ändert sich die Lage, löst ein neuer ihn ab, und der alte bekommt einen Verweis darauf. Ein Beispiel ist der [Wechsel von Hosting und Sprachmodell bei WuffChat](/de/journal/2026-12-08-wuffchat-kurswechsel/).

Nicht jede Entscheidung braucht einen ADR. Er lohnt sich, wenn sie schwer zurückzunehmen ist, mehrere Teile des Systems betrifft oder später jemand nach dem Warum fragen wird.
