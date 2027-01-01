---
title: "Ein Post-Mortem über technische Schulden"
seoTitle: "Technische Schulden mit KI-Agenten: ein Post-Mortem"
description: "Aus einem kleinen Feature wurden 13 Pull Requests, auch weil kopierter Code liegen blieb. Warum Refactoring ein Ziel braucht, das man prüfen kann."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
---

## Kontext

klarflux, eine KI-gestützte Anwendung für die Stellensuche, sollte eine kleine Prüfung dazulernen. Daraus wurden 13 Pull Requests, also einzelne Änderungspakete, in etwa vier Stunden. Mehrere Sessions arbeiteten nebeneinander, der Überblick ging verloren, und eine Änderung wich von dem ab, was ich bestellt hatte, ohne dass mich vorher jemand gefragt hätte. Ausgefallen ist nichts, aber der Tag war mir ein {{< g "post-mortem" >}}Post-Mortem{{< /g >}} wert.

## Vorgehen

Ein guter Teil des Aufwands kam nicht aus der neuen Prüfung, sondern aus altem, kopiertem Code. Das zeigte sich, als wir nach Ursachen gesucht haben und nicht nach Schuldigen. Jeder KI-Schritt war in einer eigenen Session entstanden, und jeder neue begann als Kopie des vorherigen. Manche Teile gab es dadurch bis zu viermal, und ein weiterer Schritt musste an vielen Stellen etwas anfassen.

Neu war das nicht. Ein Code-Review vier Tage vorher hatte die Kopien gefunden und empfohlen, sie vor dem nächsten KI-Schritt zusammenzuführen. In die Planung kam das nicht.

Ich war davon ausgegangen, dass regelmäßiges Aufräumen vereinbart ist, und das war es nicht. Es ist wie in einer WG ohne Putzplan: Jeder stellt sein Geschirr nur kurz ab, und irgendwann ist kein Teller mehr sauber. Auch „wir räumen öfter auf“ hilft da wenig, weil niemand sagen kann, wann es erledigt ist.

## Ergebnis

Aufgeräumt haben wir noch am selben Tag. Dabei kam sogar ein echter Fehler ans Licht: Zwei der Kopien fehlte eine Einstellung, die die anderen hatten.

Wichtiger ist, was jetzt als Signal gilt ([Grundsatz D1](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/product/principles.md)): Dieselbe Logik steht an einer dritten Stelle, ein Modul, also eine Datei mit Code, hat mehr als 300 Zeilen, oder eine Änderung berührt mehr als zwei Module. Tritt eines davon auf, kommt das Aufräumen vor der nächsten Erweiterung an dieser Stelle. Erledigt ist es, wenn das Signal verschwunden ist.

Noch ist das eine Anweisung. Damit es nicht wieder untergeht, soll die automatische Prüfung (CI) solche Signale bei jedem Pull Request zeigen. Außerdem soll immer nur eine Session gleichzeitig bauen, und wer von einer Vorgabe abweichen will, soll vorher fragen.

Das ist die Erfahrung aus einem Projekt und einem Tag. Ob die Signale gut gewählt sind, wird sich erst zeigen.

**Was ich daraus mitnehme:** Refactoring sollte bei KI-Agenten ein eigener Auftrag mit einem prüfbaren Endzustand sein, zum Beispiel „diese Logik gibt es nur noch einmal“. Messbare Schwellen für Duplikate und Modulgröße zeigen, wann es fällig ist, und Befunde aus einem Code-Review gehören in die Planung der nächsten Story.
