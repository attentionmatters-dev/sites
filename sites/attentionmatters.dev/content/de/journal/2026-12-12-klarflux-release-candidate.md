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

Vor dem ersten {{< g "release-candidate" >}}Release Candidate{{< /g >}} am 12. Dezember sollte klarflux seine Grenze deshalb selbst kennen und geordnet damit umgehen.

## Vorgehen

Wir haben einen [Budgetdeckel für den Monat](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/budget.py) gebaut. Er arbeitet wie ein Haushaltsbuch: Vor jedem Lauf zählt klarflux zusammen, was die bisherigen Läufe des Kalendermonats an KI-Kosten verzeichnet haben. Den Rest teilen sich alle Schritte, die ein Modell aufrufen, und vor jedem Stapel, also jeder Anfrage für mehrere Stellen, wird er erneut geprüft. Ab 80 Prozent steht der Verbrauch in der Zusammenfassung des Laufs.

Ist der Deckel erreicht, bleibt klarflux nicht stehen. Es sammelt weiter neue Stellen, übernimmt die Entscheidungen des Nutzers und führt die Auswahlliste fort. Nur das Modell wird nicht mehr gefragt, und der Lauf gilt als unvollständig, damit es auffällt.

Der Deckel hat Grenzen. Ein Stapel, der schon läuft, kann ihn noch überschreiten. Außerdem zählt er nur den laufenden Betrieb und nicht die Tests, mit denen wir das Modell bewerten. Das Limit beim Anbieter bleibt deshalb als äußere Grenze bestehen.

## Ergebnis

Mit dem Deckel bekam klarflux die Version `1.0.0-rc.1`. Noch am selben Tag zeigte sich eine Lücke, die kein Budget findet: Im täglichen Lauf ging mehr als die Hälfte der Antworten auf die Frage verloren, ob eine Stelle zum Profil passt. Die Antworten des Modells waren länger als erlaubt und wurden abgeschnitten, und aus einer abgeschnittenen Antwort konnte klarflux gar nichts mehr lesen. Bezahlt war sie trotzdem.

Jetzt ist pro Stelle mehr Platz. Wird eine Antwort dennoch abgeschnitten, behält klarflux die vollständigen Einträge und fragt später nur nach dem Rest erneut.

**Was ich daraus mitnehme:** Ein Budget gehört über alle LLM-Aufrufe des Betriebs, nicht nur an den einzelnen Schritt, und vorher muss feststehen, was ohne Modell weiterläuft (Graceful Degradation). Was das Geld gebracht hat, zeigt das Budget nicht. Dafür braucht es eine zweite Zahl, etwa den Anteil der verwertbaren Antworten.
