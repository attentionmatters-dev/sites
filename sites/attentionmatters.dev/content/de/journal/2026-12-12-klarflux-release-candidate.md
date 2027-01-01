---
title: "Fast fertig, und am selben Tag die nächste Lücke"
seoTitle: "KI-Kosten begrenzen: ein Budgetdeckel für LLM-Aufrufe"
description: "Ein Budgetdeckel begrenzt die KI-Kosten einer Anwendung. Was er zählt, was am Limit weiterläuft und warum er über den Nutzen der Ausgaben nichts aussagt."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
---

## Kontext

Bei einer Anwendung mit Sprachmodell kostet jeder Aufruf Geld, und ein Limit pro Aufgabe sagt noch nichts über die Summe am Monatsende. So war es bis Dezember auch bei klarflux, einer Software für die Jobsuche. Jeder Arbeitsschritt hatte eine eigene Grenze pro Lauf, den ganzen Monat begrenzte allein das Limit beim Anbieter. klarflux selbst kannte es nicht.

klarflux sollte seine Grenze deshalb selbst kennen und geordnet damit umgehen, noch vor dem ersten {{< g "release-candidate" >}}Release Candidate{{< /g >}}.

## Vorgehen

Am 9. Dezember kam der [Budgetdeckel für den Monat](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/budget.py) dazu. Er arbeitet wie ein Haushaltsbuch: Vor jedem Lauf zählt klarflux zusammen, was die bisherigen Läufe des Kalendermonats an KI-Kosten verzeichnet haben. Den Rest teilen sich alle Schritte, die ein Modell aufrufen, und vor jedem Stapel, also jeder Anfrage für mehrere Stellen, wird er erneut geprüft. Ab 80 Prozent steht der Verbrauch in der Zusammenfassung des Laufs.

Ist der Deckel erreicht, bleibt klarflux nicht stehen. Es sammelt weiter neue Stellen, übernimmt die Entscheidungen des Nutzers und führt die Auswahlliste fort. Nur das Modell wird nicht mehr gefragt, und der Lauf gilt als unvollständig, damit es auffällt.

Der Deckel hat Grenzen. Er rechnet mit den Kosten, die klarflux selbst verzeichnet, und nicht mit der Rechnung des Anbieters. Ein Stapel, der schon läuft, kann ihn noch überschreiten, höchstens aber einer je Lauf. Außerdem zählt er nur den laufenden Betrieb und nicht die Tests, mit denen wir das Modell bewerten. Das Limit beim Anbieter bleibt deshalb als zusätzliche, unabhängige Sicherung bestehen. Eine Garantie für einen Höchstbetrag ist auch beides zusammen nicht.

## Ergebnis

Am 11. Dezember haben wir die Version `1.0.0-rc.1` vorbereitet, am 12. Dezember wurde sie veröffentlicht. Am selben Tag zeigte sich eine Lücke, die kein Budget findet. Im täglichen Lauf ging für mehr als die Hälfte der Stellen die Einschätzung verloren, ob sie zum Profil passen. Das Modell beantwortet immer einen ganzen Stapel auf einmal. War diese Antwort länger als erlaubt, wurde sie abgeschnitten, und klarflux konnte dann keine einzige Einschätzung aus dem Stapel mehr lesen. Bezahlt war sie trotzdem.

Noch am 12. Dezember haben wir das behoben: Pro Stelle ist jetzt mehr Platz. Wird eine Antwort dennoch abgeschnitten, behält klarflux die vollständigen Einträge und fragt später nur nach dem Rest erneut.

**Was ich daraus mitnehme:** Ein Budget gehört über alle LLM-Aufrufe des Betriebs, nicht nur an den einzelnen Schritt, und vorher muss feststehen, was ohne Modell weiterläuft (Graceful Degradation). Was das Geld gebracht hat, zeigt das Budget nicht. Dafür braucht es eine zweite Zahl, etwa den Anteil der verwertbaren Antworten.
