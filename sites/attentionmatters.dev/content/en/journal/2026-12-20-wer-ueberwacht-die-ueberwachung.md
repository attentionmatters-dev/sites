---
title: "Who watches the watchers?"
seoTitle: "Monitoring down? How to notice in time"
description: "If the monitoring itself fails, it goes quiet, and that looks like a healthy system. A dead man’s switch turns the silence into an alarm."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
sourceHash: "0e90f0cc207e95e6"
machineTranslated: true
---

## Context

Monitoring that runs on the server it watches goes down with it. That is like a burglar alarm on the same circuit as the house: if the power fails, the siren stays silent, too.

That was the first plan for fruehlux, my cloud platform. I decided against it, and the monitoring now runs separately from the platform. But that only moved the question: who notices when the monitoring itself fails? Nobody misses an alert that is never sent.

## Approach

The answer is a sign of life, a so-called heartbeat, that has to arrive regularly. Train drivers know this from the {{< g "totmannschalter" >}}dead man’s switch{{< /g >}}, and monitoring uses the same name: if they do not confirm at short intervals that they are there, the train brakes. It is not the signal that triggers something, but its absence.

Our chain has three links:

1. **The platform** sends its readings to the monitoring of its own accord (push). If nothing arrives for ten minutes, the monitoring raises the alarm.
2. **The monitoring** sends [a sign of life every five minutes](https://github.com/attentionmatters-dev/fruehlux/blob/main/monitoring/grafana/provisioning/alerting/policies.yaml) to an external service that has nothing to do with my infrastructure. It only goes out as long as Prometheus, which collects the readings, and Grafana, which triggers the alerts, are working.
3. **The external service** waits for this signal. If it fails to arrive for around a quarter of an hour, the service sends me a message.

## Result

The chain has been in operation since 20 December. Beforehand, we tried it out on a test system, still without the external service: the first sign of life arrived about a minute after the start. That shows that the signal is sent. It does not yet play through an outage up to the message to me.

However, the sign of life only says that the path on which it is sent works, and not that every rule and every notification does. Whether the applications are well has to be checked by other rules, for example whether a website answers. Nor does it notice a rule that is set up wrongly.

And the chain ends somewhere. If the external service fails at the same time as the monitoring, or if the route by which both notify me is disrupted, I learn nothing. This gap remains, because someone would have to watch a third system, too. And even the separate monitoring needs looking after.

**What I take away from this:** If you want to notice that a server has failed, you need monitoring on separate infrastructure and a dead man’s switch at an independent service. The heartbeat must come from the alerting chain itself and not just from the server it runs on. It only shows that this one path works, and not that the whole monitoring is working or that the applications are healthy.
