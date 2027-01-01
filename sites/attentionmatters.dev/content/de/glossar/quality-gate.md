---
title: "Quality Gate"
seoTitle: "Was ist ein Quality Gate? Einfach erklärt"
description: "Ein Quality Gate lässt eine Änderung nur durch, wenn sie festgelegte Prüfungen besteht. Was ein Fehlschlag aufhält und warum jede Quote ein „wovon“ braucht."
match: ["Quality Gate", "Quality Gates"]
---

Ein Quality Gate ist eine automatische Prüfung in der CI-Pipeline, die eine Änderung bestehen muss, bevor sie übernommen wird. Schlägt sie fehl, bleibt die Änderung draußen, und der bisherige Stand läuft unverändert weiter. Geprüft wird, was sich messen lässt: Tests grün, kein bekanntes schweres Sicherheitsproblem, {{< g "evaluation" >}}Evaluation{{< /g >}} über dem Zielwert.

Am Flughafen ist das die Sicherheitskontrolle. Niemand verhandelt dort, ob die Flasche Wasser diesmal mit darf. Die Regel steht vorher fest, und sie gilt für alle gleich.

Manche Gates sperren die Übernahme technisch, andere melden einen Fehlschlag, über den ein Mensch entscheidet.

Zu jeder Schwelle in Prozent gehört die Angabe, wovon. Zwei Beispiele aus WuffChat:

- **80 Prozent Testabdeckung** heißt: Von 100 geänderten Codezeilen müssen mindestens 80 von einem Test durchlaufen werden. Über den älteren Code sagt der Wert nichts.
- **85 Prozent Antwortqualität** heißt: Von 100 geprüften Kriterien im {{< g "testset" >}}Testset{{< /g >}} müssen mindestens 85 erfüllt sein. Einige Grenzfälle müssen zusätzlich ohne Ausnahme bestehen, weil ein guter Durchschnitt sie sonst verdecken könnte.

Welche Schwelle richtig ist, hängt vom Projekt und vom möglichen Schaden ab, einen allgemeingültigen Wert gibt es nicht.

Ein Quality Gate wird nicht müde und macht keine Ausnahmen aus Zeitdruck. Das zählt besonders, wenn Agenten Code schreiben und niemand jede Zeile liest. Es findet aber nur, wonach es sucht. Ein Qualitätsziel ohne automatische Prüfung gilt bei mir deshalb ausdrücklich als offen.

Was zu tun ist, wenn ein Gate ohne Grund rot wird, zeigt der Beitrag [Dreimal wiegen statt einmal]({{< relref "/journal/2026-12-09-klarflux-quality-gate" >}}).
