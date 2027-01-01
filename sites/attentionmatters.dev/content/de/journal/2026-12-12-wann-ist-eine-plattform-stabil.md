---
title: "Wann ist eine Plattform stabil?"
seoTitle: "Production Readiness: Wann ist eine Plattform bereit?"
description: "„Stabil“ ist ein Gefühl, solange niemand aufschreibt, was es heißt. Welche prüfbaren Kriterien zeigen, dass eine Plattform bereit für den Betrieb ist."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
---

## Kontext

„Stabil“ ist ein Gefühl, solange niemand aufschreibt, was es heißt. Auf fruehlux, meiner Cloud-Plattform, laufen inzwischen meine Websites und der Chatbot WuffChat. Von außen sieht das fertig aus. Als am 11. Dezember nach einem geplanten Neuaufbau alle Seiten ausfielen, hat mich aber kein Alarm gewarnt. Bemerkt habe ich es erst an einer Zertifikatswarnung im Browser.

## Vorgehen

Ob eine Plattform bereit ist, lässt sich mit einer Liste prüfen. Beim Hausbau ist das die Bauabnahme: Niemand fragt, ob sich das Haus fertig anfühlt, sondern man geht gemeinsam Punkt für Punkt durch. Im Betrieb von Software heißt so eine Liste Production Readiness Review.

Drei Wege standen zur Wahl. Wir hätten den heutigen Stand einfach stabil nennen können, aber dagegen sprach der unbemerkte Ausfall. Wir hätten auch erst eine zweite Umgebung und weitere Absicherungen bauen können, das wäre für eine kleine Plattform zu viel auf einmal gewesen. Entschieden habe ich mich für den Weg dazwischen: einen {{< g "release-candidate" >}}Release Candidate{{< /g >}} mit Kriterien, die sich nachprüfen lassen. Die wichtigsten beschreiben, was dann gelten muss:

- **Erreichbar:** Jede Adresse antwortet mit gültigem Zertifikat, und das in 99 Prozent der Zeit, von außen gemessen.
- **Bemerkt:** Von einem Ausfall erfahre ich innerhalb von 15 Minuten.
- **Wiederherstellbar:** Ein Neuaufbau von null bringt alle Seiten innerhalb einer Stunde zurück, ohne von Hand kopierte Werte.
- **Geübt:** Zu jedem Alarm muss es eine Anleitung geben, ein {{< g "runbook" >}}Runbook{{< /g >}}, und mindestens eine Übung mit einem absichtlich eingebauten Fehler muss gelaufen sein.

99 Prozent klingt nach viel, erlaubt aber gut sieben Stunden Ausfall im Monat. Mehr kann ich mit einem einzelnen Server nicht seriös versprechen. Es ist ein Ziel und keine Garantie, in der Fachsprache ein Service Level Objective, kurz SLO.

## Ergebnis

Die Liste steht, erfüllt ist sie noch nicht. Den Weg dorthin beschreibt [unsere Roadmap](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/roadmap.md#release-candidate-1). Es fehlen vor allem die Überwachung mit Alarmen, die Notfallübung und der Neuaufbau ohne Handgriffe.

Sind alle Punkte belegt, nehme ich den Stand ab, und er wird zum Release Candidate. Danach kommen 14 Tage lang nur noch Fehlerbehebungen in die Plattform, neue Versionen der Anwendungen sind davon ausgenommen. Bleibt sie in dieser Zeit ohne schweren Vorfall, wird daraus Version 1.0. Passiert einer, gibt es nach der Behebung einen neuen Kandidaten, und die Frist beginnt von vorn.

**Was ich daraus mitnehme:** Ein Production Readiness Review macht aus „stabil“ eine prüfbare Aussage, und die Wiederherstellung gehört genauso hinein wie die Erreichbarkeit. Ein Service Level Objective muss zur Architektur passen, und erst eine Bewährungszeit zeigt, ob die Kriterien im Betrieb halten.
