---
title: "Nicht nur wollen, sondern können"
seoTitle: "KI-Matching: Interesse und Fähigkeit getrennt prüfen"
description: "Ein Matching sollte nicht nur fragen, was jemand will, sondern auch, was jemand kann. Warum dafür ein kurzes Profil reicht und ein Titel als Beleg nicht genügt."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "matching"]
---

## Kontext

Eine Option, die gut klingt, ist noch keine, die passt. Ein guter Bergführer fragt deshalb nicht nur, welche Tour jemand gehen möchte, sondern auch nach Kondition und Ausrüstung.

klarflux ist eine Software, die Stellenanzeigen mit dem Profil eines Nutzers abgleicht. Ihre Passungsprüfung, ein kleines Sprachmodell, hat bisher vor allem gefragt, ob jemand eine Rolle will. Ob jemand sie auch ausfüllen kann, kam nicht vor. Dazu kam eine zweite Lücke: Manche Anzeigen liegen nur mit Titel vor, und auch die konnten als passend gelten, obwohl über die Anforderungen nichts bekannt war.

## Vorgehen

Naheliegend wäre gewesen, dem Modell alles mitzugeben, was über die Erfahrung des Nutzers gespeichert ist. Das ist aber viel Text mit vielen Details, die für diese Frage keine Rolle spielen. Wir haben das Profil stattdessen um einen kurzen Abschnitt zu den Fähigkeiten ergänzt, mit drei Gruppen: was jemand kann, was gerade im Aufbau ist und was fehlt. Er ist kurz genug, dass ihn der Nutzer vollständig prüfen und freigeben kann.

Verlangt eine Anzeige etwas zwingend, das fehlt und für die Rolle zentral ist, passt sie nicht. Was nur wünschenswert ist oder sich lernen lässt, schließt dagegen nie aus.

Ein Titel allein reicht nie für „passt“. Weil das eine feste Regel ist und keine Einschätzung, setzt sie [zusätzlich der Code](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/role_fit.py) durch: Antwortet das Modell ohne Anzeigentext trotzdem mit „passt“, macht der Code daraus „unsicher“.

## Ergebnis

Die Passungsprüfung beantwortet jetzt zwei Fragen statt einer. Ob sie dabei zu streng wird, haben wir mit einem Testsatz aus erfundenen Anzeigen geprüft, den wir um Fälle mit fehlender Pflichtanforderung und mit nur wünschenswerten Anforderungen erweitert haben. Wir haben die 19 Testfälle zehnmal durchlaufen lassen, und in keinem Lauf hat sie eine passende Anzeige als unpassend eingestuft. Ein bis zwei passende galten je Lauf allerdings als „unsicher“, und ein Testsatz zeigt nur, was in ihm vorkommt.

Für das {{< g "quality-gate" >}}Quality Gate{{< /g >}} diente dieses Ergebnis damals als Vergleichswert für die nächste Änderung.

**Was ich daraus mitnehme:** Interesse und Fähigkeit sind zwei Fragen und brauchen eigene Belege. Ein kurzes, geprüftes Kompetenzprofil im Prompt ist gutes Context Engineering, weil es nur enthält, was für die Frage zählt. Was eine feste Regel ist, gehört als Guardrail in den Code und nicht nur in den Prompt.
