---
title: "Precision und Recall"
seoTitle: "Precision und Recall einfach erklärt, mit Rechenbeispiel"
description: "Precision: Wie viele der ausgewählten Treffer passen? Recall: Wie viele der passenden Treffer wurden ausgewählt? Der Unterschied an einem Beispiel."
match: ["Precision", "Recall"]
---

Precision und Recall messen, wie gut eine Auswahl ist. Precision ist der Anteil der ausgewählten Treffer, die wirklich passen. Recall ist der Anteil der passenden Treffer, die ausgewählt wurden.

Ein erfundenes Beispiel: In einem Waldstück stehen 20 essbare Pilze. Ein Sammler kommt mit 10 Pilzen im Korb zurück, 8 davon sind essbar, 2 giftig.

- **Precision:** 8 von 10 Pilzen im Korb sind essbar, also 80 Prozent. Geteilt wird durch alles, was ausgewählt wurde.
- **Recall:** 8 von 20 essbaren Pilzen im Wald hat er gefunden, also 40 Prozent. Geteilt wird durch alles, was hätte ausgewählt werden sollen.

Welcher Wert wichtiger ist, hängt davon ab, welcher Fehler mehr schadet. Beim Pilzsammeln ist es der giftige Pilz im Korb, also zählt die Precision. Wer dagegen nichts Wichtiges verpassen will, achtet auf den Recall. Beides zugleich ist oft schwer: Wer strenger auswählt, erhöht häufig die Precision, übersieht aber mehr. Wer alles einsammelt, hat perfekten Recall und einen gefährlichen Korb. Nur ein besseres Verfahren kann beide Werte zugleich verbessern.

Die Precision lässt sich an der Auswahl selbst prüfen. Beim Recall ist das schwieriger, denn wie viele Pilze noch im Wald stehen, weiß der Sammler nicht. Der Recall lässt sich deshalb meist nur mit einer Stichprobe schätzen. Wie eine Stichprobe bei einer Software für Stellenanzeigen Übersehenes aufdeckt, auch ohne den Recall schon zu beziffern, steht im [Beitrag zur Recall-Probe]({{< relref "/journal/2026-12-16-klarflux-evaluation" >}}).
