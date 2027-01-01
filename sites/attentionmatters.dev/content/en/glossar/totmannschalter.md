---
title: "Dead man’s switch"
seoTitle: "What is a dead man’s switch in monitoring?"
description: "A dead man’s switch raises the alarm when a sign of life fails to arrive. That way, you notice when the monitoring itself is no longer running."
match: ["Totmannschalter"]
sourceHash: "e90bef0d389ea4b6"
machineTranslated: true
---

A dead man’s switch in monitoring raises the alarm when a regular sign of life fails to arrive. The monitoring sends this signal, also called a heartbeat, to an independent service every few minutes. If it stops coming, that service raises the alarm.

The principle is familiar from the railway. At short intervals, train drivers confirm that they are still there. If they do not, the train brakes.

This solves a basic problem of monitoring: if it fails, it falls silent, and silence looks exactly like a system without a fault. The dead man’s switch turns this around and treats the silence as an alarm.

Two things have to be right for this. The service must run independently of the monitoring, otherwise both can fail together. That also applies to the route by which the message arrives: if both use the same one, it can fail for both. And the signal must come from the monitoring itself. If only the server it runs on reports in, the monitoring can still have stopped.

The sign of life only shows that the path on which it was sent has worked. It does not say whether every rule and every notification works. Whether the applications work is something the monitoring has to check itself. How we set it up is described in the post [Who watches the watchers?](/en/journal/2026-12-20-wer-ueberwacht-die-ueberwachung/)
