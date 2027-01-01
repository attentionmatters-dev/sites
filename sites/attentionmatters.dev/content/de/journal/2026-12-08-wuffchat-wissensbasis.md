---
title: "Das Wissen zieht aus Excel aus"
seoTitle: "Fachwissen aus Excel für eine KI nachvollziehbar machen"
description: "Fachwissen für eine KI liegt oft in Excel. Als Textdateien unter Versionskontrolle wird jede Änderung sichtbar. Ob der Inhalt stimmt, prüft weiter ein Mensch."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
---

## Kontext

Wenn eine KI mit Fachwissen antwortet, will ich nachsehen können, was genau in diesem Wissen steht und wer es wann geändert hat. Bei WuffChat, dem Chatbot für Hundehalter, ging das schlecht. Das Wissen lag in einer Excel-Datei, aus der die alte Version eine Datenbank befüllt hat. Für die neue Version sollte es als Text im Repository liegen, wo jede Änderung Zeile für Zeile sichtbar ist.

## Vorgehen

Beim Umzug durfte sich nichts unbemerkt verändern. Deshalb haben wir nichts von Hand kopiert, sondern [ein kleines Skript](https://github.com/attentionmatters-dev/dogbot/pull/51) geschrieben, das aus jedem Tabellenblatt eine Markdown-Datei macht, also eine einfache Textdatei mit Überschriften. Darin stehen 20 Verhaltensweisen, 11 Übungen, 17 Rassegruppen, 503 Rassen, die vier Instinkte und sechs allgemeine Themen.

Dabei kam ein Fehler ans Licht, der in einer Tabelle leicht zu übersehen ist. Jede Rasse gehört zu einer Gruppe mit einem Code wie „1.2“. Excel hatte solche Codes für ein Datum gehalten, und so war aus der Gruppe 1.2 der 1. Februar 2025 geworden. Das Skript macht daraus wieder den Code. Findet es am Ende noch ein Datum, bricht es ab, statt den falschen Wert weiterzugeben.

Eine Lücke gab es auch: Bei zehn Verhaltensweisen fehlte die Erste Hilfe, also der Rat, was der Mensch tun kann. Dafür haben wir Entwürfe geschrieben, die nur Übungen aus derselben Wissensbasis verwenden. Ob sie fachlich stimmen, kann kein Skript entscheiden.

Nachtrag vom 11. Dezember: Ich habe die zehn Entwürfe einzeln geprüft, zwei davon nach meinem Feedback umschreiben lassen und [alle freigegeben](https://github.com/attentionmatters-dev/dogbot/pull/78).

## Ergebnis

Seitdem sind die Textdateien die Quelle, nicht mehr die Tabelle. Jede Änderung daran ist ein Pull Request: Man sieht, wer was wann geändert hat, und kann die alte und die neue Fassung vergleichen, bevor WuffChat damit arbeitet.

Richtig wird das Wissen dadurch nicht von selbst. Die Versionierung zeigt, was sich geändert hat, und die Prüfungen im Skript finden nur Fehler, nach denen wir suchen. Tippfehler in den Überschriften haben wir sogar bewusst stehen lassen, weil die Umwandlung den Inhalt nicht nebenbei verändern sollte.

**Was ich daraus mitnehme:** Fachwissen für ein Sprachmodell gehört als Text unter Versionskontrolle (Knowledge as Code), dann lässt sich jede Änderung im Review prüfen. Die Konvertierung sollte bei unerwarteten Werten abbrechen (Fail Fast), und die fachliche Freigabe bleibt bei einem Menschen.
