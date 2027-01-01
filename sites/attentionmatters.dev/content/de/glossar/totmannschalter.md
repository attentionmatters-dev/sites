---
title: "Totmannschalter"
seoTitle: "Was ist ein Totmannschalter im Monitoring?"
description: "Ein Totmannschalter (Dead Man’s Switch) schlägt Alarm, wenn ein Lebenszeichen ausbleibt. So fällt auf, wenn die Überwachung selbst nicht mehr läuft."
match: ["Totmannschalter"]
---

Ein Totmannschalter im Monitoring, auf Englisch Dead Man’s Switch, schlägt Alarm, wenn ein regelmäßiges Lebenszeichen ausbleibt. Die Überwachung schickt dieses Zeichen, auch Heartbeat genannt, alle paar Minuten an einen unabhängigen Dienst. Kommt es nicht mehr, schlägt dieser Dienst Alarm.

Das Prinzip kennt man von der Lokomotive. Dort bestätigt der Lokführer in kurzen Abständen, dass er noch da ist. Tut er es nicht, bremst der Zug.

Das löst ein Grundproblem der Überwachung: Fällt sie aus, schweigt sie, und Schweigen sieht genauso aus wie ein System ohne Störung. Der Totmannschalter dreht das um und behandelt die Stille als Alarm.

Dafür müssen zwei Dinge stimmen. Der Dienst muss unabhängig von der Überwachung laufen, sonst können beide zusammen ausfallen. Das gilt auch für den Weg, auf dem die Nachricht ankommt: Nutzen beide denselben, kann er für beide ausfallen. Und das Zeichen muss aus der Überwachung selbst kommen. Meldet sich nur der Server, auf dem sie läuft, kann sie trotzdem stillstehen.

Das Lebenszeichen belegt nur, dass der Weg funktioniert hat, auf dem es verschickt wurde. Ob jede Regel und jede Benachrichtigung arbeitet, sagt es nicht. Ob die Anwendungen funktionieren, muss die Überwachung selbst prüfen. Wie wir es eingerichtet haben, steht im Beitrag [Wer überwacht die Überwachung?](/de/journal/2026-12-20-wer-ueberwacht-die-ueberwachung/)
