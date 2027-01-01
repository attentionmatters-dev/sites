---
title: "GitOps"
seoTitle: "Was ist GitOps? Einfach erklärt"
description: "Bei GitOps steht in Git, wie ein System aussehen soll, und ein Werkzeug stellt diesen Stand laufend her. Was das bringt und was nicht dazugehört."
match: ["GitOps"]
---

GitOps ist eine Arbeitsweise, bei der in Git steht, wie ein System aussehen soll. Ein Werkzeug vergleicht diesen gewünschten Stand laufend mit dem tatsächlichen und gleicht Abweichungen aus.

Das funktioniert wie ein Thermostat. Man stellt die gewünschte Temperatur ein, und die Heizung regelt nach, auch wenn zwischendurch jemand das Fenster öffnet.

Darin liegt der Unterschied zu einer Auslieferung, die nur durch eine Änderung in Git ausgelöst wird. Dort bringt eine Pipeline die neue Version einmal auf den Server und schaut danach nicht mehr hin. Bei GitOps wird weiter verglichen, sodass auch eine spätere Änderung von Hand auffällt und korrigiert wird, soweit sie etwas betrifft, das in Git beschrieben ist.

Der größte Vorteil ist die Nachvollziehbarkeit: Jede Änderung am gewünschten Stand hat einen Eintrag mit Zeitpunkt und Urheber, im besten Fall auch mit Grund. Sie kann vorher geprüft und wieder zurückgenommen werden. Was jemand direkt am laufenden System verstellt, steht dort nicht. Zurückgenommen wird aber nur, was in Git beschrieben ist. Gespeicherte Daten einer Anwendung gehören nicht dazu, sie brauchen eine eigene Sicherung.

Den Weg einer Version mit GitOps zeigt der Beitrag [WuffChat läuft auf meinem Cluster](/de/journal/2026-12-09-dogbot-laeuft/).
