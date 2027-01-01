---
title: "So hängt alles zusammen"
seoTitle: "Architektur von Attention Matters im Überblick"
seoDescription: "Ein Bild zeigt, wie WuffChat, klarflux und die Website auf der Plattform fruehlux laufen und wie Änderungen dorthin kommen."
description: "Meine Projekte haben jeweils ein eigenes Repository. Wie sie zusammenspielen, erschließt sich daraus aber nicht unmittelbar. Das Bild zeigt den Gesamtzusammenhang. Über die unterstrichenen Namen geht es weiter in die Tiefe."
layout: "landscape"
area: "projects"
slug: "architektur"
---

## Ein Weg für jede Änderung {#weg}

Ich definiere das Ziel und die Architektur, Claude schreibt den Code. Weil wir beide Fehler machen, durchläuft jede Änderung automatisierte Prüfungen, bevor sie ausgeliefert wird. Die Regeln dafür sind projektübergreifend definiert.

## Damit die Bilder aktuell bleiben {#bilder}

Die ersten Architekturbilder waren von Hand gezeichnet und zugegebenermaßen schnell veraltet: klarflux hatte bereits eine eigene Web-App, im Bild fehlte sie noch. Deshalb haben wir ein kleines Programm entwickelt, das die Bilder generiert und täglich mit dem Code abgleicht. Neue oder weggefallene Bausteine werden automatisch gemeldet.
