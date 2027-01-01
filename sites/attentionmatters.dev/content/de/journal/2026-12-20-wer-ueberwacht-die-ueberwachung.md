---
title: "Wer überwacht die Überwachung?"
seoTitle: "Monitoring ausgefallen? So merkt man es rechtzeitig"
description: "Fällt das Monitoring selbst aus, bleibt es still, und das sieht aus wie ein gesundes System. Ein Totmannschalter (Dead Man’s Switch) macht die Stille zum Alarm."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
---

## Kontext

Ein Monitoring, das auf dem Server läuft, den es überwacht, fällt mit ihm aus. Das ist wie eine Alarmanlage am selben Stromkreis wie das Haus: Fällt der Strom aus, bleibt auch die Sirene stumm.

So war es bei fruehlux, meiner Cloud-Plattform, zuerst geplant. Ich habe mich dagegen entschieden, und die Überwachung läuft jetzt getrennt von der Plattform. Damit war die Frage aber nur verschoben: Wer merkt es, wenn die Überwachung selbst ausfällt? Ein Alarm, der nie gesendet wird, fällt niemandem auf.

## Vorgehen

Die Antwort ist ein Lebenszeichen, ein sogenannter Heartbeat, das regelmäßig kommen muss. Lokführer kennen das vom {{< g "totmannschalter" >}}Totmannschalter{{< /g >}}, im Monitoring heißt er Dead Man’s Switch: Bestätigen sie nicht in kurzen Abständen, dass sie da sind, bremst der Zug. Nicht das Signal löst etwas aus, sondern sein Ausbleiben.

Bei uns hat die Kette drei Glieder:

1. **Die Plattform** schickt ihre Messwerte von sich aus an die Überwachung (Push). Kommt zehn Minuten nichts an, schlägt die Überwachung Alarm.
2. **Die Überwachung** schickt [alle fünf Minuten ein Lebenszeichen](https://github.com/attentionmatters-dev/fruehlux/blob/main/monitoring/grafana/provisioning/alerting/policies.yaml) an einen externen Dienst, der nichts mit meiner Infrastruktur zu tun hat. Es geht nur heraus, solange Prometheus, das die Messwerte sammelt, und Grafana, das die Alarme auslöst, arbeiten.
3. **Der externe Dienst** wartet auf dieses Zeichen. Bleibt es rund eine Viertelstunde aus, meldet er sich bei mir.

## Ergebnis

Seit dem 20. Dezember ist die Kette in Betrieb. Vorab haben wir sie auf einem Testsystem ausprobiert, noch ohne den externen Dienst: Das erste Lebenszeichen kam etwa eine Minute nach dem Start an. Das zeigt, dass das Signal verschickt wird. Ein Ausfall bis zur Nachricht an mich ist damit noch nicht durchgespielt.

Das Lebenszeichen sagt allerdings nur, dass der Weg funktioniert, auf dem es verschickt wird, und nicht, dass jede Regel und jede Benachrichtigung arbeitet. Ob es den Anwendungen gut geht, müssen andere Regeln prüfen, zum Beispiel, ob eine Website antwortet. Auch eine falsch eingestellte Regel bemerkt es nicht.

Und irgendwo endet die Kette. Fällt der externe Dienst zur selben Zeit aus wie die Überwachung oder ist der Weg gestört, auf dem mich beide benachrichtigen, erfahre ich nichts. Diese Lücke bleibt, denn auch ein drittes System müsste wieder jemand überwachen. Und schon die getrennte Überwachung will gewartet werden.

**Was ich daraus mitnehme:** Wer den Ausfall eines Servers bemerken will, braucht ein Monitoring auf getrennter Infrastruktur und einen Dead Man’s Switch bei einem unabhängigen Dienst. Der Heartbeat muss aus der Alarmkette selbst kommen und nicht nur vom Server, auf dem sie läuft. Er belegt nur, dass dieser eine Weg funktioniert, und nicht, dass die ganze Überwachung arbeitet oder die Anwendungen gesund sind.
