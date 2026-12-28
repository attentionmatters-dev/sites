---
title: "Wie bemerkt man Fehler, die keine Fehlermeldung erzeugen?"
seoTitle: "Stille Fehler in einer Pipeline mit Health Checks finden"
description: "Ein Lauf kann grün sein, obwohl ein Schritt nichts geliefert hat. Wie ein Health Check das meldet und warum auch Aussortiertes geprüft werden muss."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
---

## Kontext

Ein Lauf ohne Fehlermeldung ist noch kein guter Lauf. klarflux ist eine Software, die jeden Tag Stellenanzeigen einsammelt und vorsortiert. Einer ihrer Schritte sollte zu Anzeigen aus E-Mail-Alerts den vollständigen Text nachschlagen. Er lief jeden Tag ohne Fehler durch und schlug trotzdem [keinen einzigen Text nach](https://github.com/attentionmatters-dev/klarflux/pull/299), weil er die Anzeigen aus den Alerts gar nicht sah. Aus seiner Sicht gab es nichts zu tun. Solche stillen Fehler (Silent Failures) meldet niemand.

In einer Fabrik wäre das ein Fließband, das läuft, ohne dass am Ende etwas ankommt. Gute Fabriken prüfen deshalb zweierlei: Am Ende des Bands zählt jemand, ob die erwartete Menge ankommt, und aus der Ausschusskiste zieht jemand Stichproben, ob dort gute Teile liegen.

## Vorgehen

Für den Zähler am Bandende haben wir einen [Health Check](https://github.com/attentionmatters-dev/klarflux/pull/309) gebaut. Er vergleicht nach jedem Lauf, was wichtige Schritte geliefert haben, mit dem, was nach den Eingaben zu erwarten war. Enthielten die Alerts des Tages zum Beispiel Anzeigen und der Schritt sieht keine davon, dann ist das ein Befund. Der Lauf gilt als *partial*, also teilweise fehlgeschlagen, und die Zusammenfassung nennt die erwarteten Zahlen. Entscheidend ist, dass der Vergleich bei den Eingaben des ganzen Laufs ansetzt. Den Schritt selbst zu fragen hätte nicht geholfen, denn er hielt ja alles für erledigt.

Für die Ausschusskiste haben wir eine [wöchentliche Stichprobe](https://github.com/attentionmatters-dev/klarflux/pull/314) vorgesehen, und die hat zwei Teile. Die Auswahl trifft der Code: Er markiert je Woche bis zu 20 aussortierte Anzeigen, und bei gleicher Datenbasis fällt die Auswahl innerhalb einer Woche immer gleich aus. Die Beurteilung ist ein eigener Schritt: Claude sieht die markierten Anzeigen durch, und als falscher Ausschluss, also als Anzeige, die hätte bleiben müssen, zählt nur, was der Nutzer bestätigt. Gespeichert wird er zusammen mit der Regel, die ihn ausgelöst hat.

## Ergebnis

Der Fehler aus dem Beispiel hätte mit dem Health Check schon den ersten betroffenen Lauf auf *partial* gesetzt. Gefunden wird aber nur, wofür es eine Regel gibt. Ein Schritt, der zu wenig liefert statt gar nichts, kann weiter durchrutschen.

Auch die Stichprobe hat Grenzen. Eine markierte Anzeige sagt noch nichts, solange sie niemand beurteilt hat, und 20 Anzeigen zeigen eher eine Richtung als einen Beweis.

**Was ich daraus mitnehme:** Silent Failures findet ein Health Check, der Ausgaben gegen Erwartungen aus den Eingaben prüft. Fehlerbehandlung allein reicht dafür nicht. Und wer filtert, braucht zusätzlich eine Stichprobe aus dem Aussortierten, denn erst mit ihr lässt sich der {{< g "precision-und-recall" >}}Recall{{< /g >}} abschätzen.
