---
title: "Runbook"
seoTitle: "Was ist ein Runbook? Definition und Aufbau"
description: "Ein Runbook sagt bei einem Alarm Schritt für Schritt, was zu tun ist: Anzeichen, Prüfung, Maßnahme und die Kontrolle, ob es geholfen hat."
match: ["Runbook", "Runbooks"]
---

Ein Runbook ist eine Anleitung für einen bestimmten Alarm oder eine bestimmte Aufgabe im Betrieb. Es ist für den Moment geschrieben, in dem jemand unter Druck handeln muss und keine Zeit hat, sich erst einzuarbeiten.

Im Flugzeug liegt dafür die Notfall-Checkliste bereit. Bei einer Störung improvisiert niemand, sondern arbeitet ab, was in Ruhe geschrieben und geübt wurde.

Ein guter Eintrag führt durch vier Schritte:

- **Anzeichen:** Was sieht man? Zum Beispiel: Eine Website antwortet nicht.
- **Prüfung:** Woran liegt es? Antworten die anderen Seiten noch, ist wahrscheinlich nur diese eine Anwendung betroffen.
- **Maßnahme:** Was hilft? Wurde die Anwendung kurz vorher geändert, ist das ein Hinweis, aber noch kein Grund, die Änderung zurückzunehmen. Erst wenn die Prüfung ihn bestätigt und der Weg zurück geeignet ist, wird sie rückgängig gemacht.
- **Kontrolle:** Hat es geholfen? Entscheidend ist, dass die Seite bei einem Aufruf wieder richtig antwortet, und nicht nur, dass der Alarm verschwunden ist. Wenn nicht, steht dort, wie es weitergeht oder wen man dazuholt.

Ein Runbook kann mit jeder Änderung am System veralten. Ob es noch stimmt, zeigt am besten eine angekündigte Übung, bei der jemand kontrolliert einen Fehler auslöst und ihn nach dem Runbook behebt. Und es deckt nur ab, womit man gerechnet hat.

Welche Kriterien neben Runbooks zu einem stabilen Betrieb gehören, steht im Beitrag [Wann ist eine Plattform stabil?](/de/journal/2026-12-12-wann-ist-eine-plattform-stabil/)
