---
title: "Quality Gate"
seoTitle: "Was ist ein Quality Gate? Einfach erklärt"
description: "Ein Quality Gate lässt eine Änderung nur durch, wenn sie festgelegte Prüfungen besteht. Was ein Fehlschlag aufhält und warum jede Quote ein „wovon“ braucht."
match: ["Quality Gate", "Quality Gates"]
---

Ein Quality Gate ist eine Prüfung, die bestanden sein muss, bevor der nächste Schritt folgt, etwa bevor eine Änderung übernommen wird. Schlägt sie fehl, bleibt die Änderung draußen, bis der Fehler behoben ist oder jemand ausdrücklich eine Ausnahme zulässt. In unseren Projekten laufen diese Prüfungen automatisch in der CI-Pipeline. Geprüft wird, was sich messen lässt: Tests grün, kein bekanntes schweres Sicherheitsproblem, {{< g "evaluation" >}}Evaluation{{< /g >}} über dem Zielwert.

Am Flughafen ist das die Sicherheitskontrolle. Niemand verhandelt dort, ob die Flasche Wasser diesmal mit darf. Die Regel steht vorher fest.

Eine Prüfung, die einen Fehlschlag nur meldet, ist dagegen ein Hinweis und kein Gate. Dass die Übernahme wirklich gesperrt ist, legen bei uns erst die Schutzregeln des Repositorys fest, nicht die Prüfung selbst.

Zu jeder Schwelle in Prozent gehört die Angabe, wovon. Zwei Beispiele aus WuffChat:

- **80 Prozent Testabdeckung** heißt: Von 100 geänderten Codezeilen, für die Abdeckung gemessen wird, müssen mindestens 80 von einem Test durchlaufen werden. Über den älteren Code sagt der Wert nichts.
- **85 Prozent Antwortqualität** heißt: Von 100 geprüften Kriterien im {{< g "testset" >}}Testset{{< /g >}} müssen mindestens 85 erfüllt sein. Einige Grenzfälle müssen zusätzlich ohne Ausnahme bestehen, weil ein guter Durchschnitt sie sonst verdecken könnte.

Welche Schwelle richtig ist, hängt vom Projekt und vom möglichen Schaden ab, einen allgemeingültigen Wert gibt es nicht.

Eine automatische Prüfung wird nicht müde und macht von sich aus keine Ausnahmen aus Zeitdruck. Das zählt besonders, wenn Agenten Code schreiben und niemand jede Zeile liest. Sie findet aber nur, wonach sie sucht. Ein Qualitätsziel ohne automatische Prüfung gilt bei mir deshalb ausdrücklich als offen.

Was zu tun ist, wenn ein Gate ohne Grund rot wird, zeigt der Beitrag [Dreimal wiegen statt einmal]({{< relref "/journal/2026-12-09-klarflux-quality-gate" >}}).
