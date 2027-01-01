---
title: "Which metrics belong on a project page?"
seoTitle: "Software KPIs: a few metrics that tell you something"
description: "Out of dozens of readings, choose the few that show whether an application runs well: which decision depends on them, and for which period?"
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
sourceHash: "571739049325e1c0"
machineTranslated: true
---

## Context

Since the monitoring has been running, there have been dozens of readings for my projects: memory, response times, error rates, deliveries. Only a few of them were to go on the project pages of this website, as KPIs, that is, metrics by which you measure success. If you show all of them, nobody gets anything out of them any more.

A car solves the same problem. The dashboard shows speed, fuel level and a few warning lights. The many other values from the control unit are read by the garage.

## Approach

A number only goes up front if it says something about what reaches the user and if it can trigger a decision. It always comes with the period it covers and something to compare it with.

For fruehlux, my cloud platform, there are two:

- **Availability:** the share of checks in the last 30 days in which the sites answered. Measuring only began on 20 December. The target is 99 per cent. If the value is below that, we need to find out what is disturbing operation.
- **Time to live** (lead time for changes): how long it takes on average until a change that has been checked and accepted is delivered. For comparison, there are the levels from the DORA report, an annual study on the performance of software teams. If the number grows noticeably, delivery is the first place to look.

For WuffChat, it is the quality of the answers: the share of criteria met in a weekly {{< g "evaluation" >}}evaluation{{< /g >}}. The target is 85 per cent, and below that there is to be an alert. Then there are checks with a yes or no, for example that the chatbot gives no risky advice.

[Everything else stays in the garage](https://github.com/attentionmatters-dev/fruehlux/pull/159), for example utilisation and error rates. These values are not unimportant, but they help with finding a cause and not with judging from the outside.

## Result

The project pages now have a *Performance* section where these numbers are to appear as soon as they have been measured. A first analysis for fruehlux showed an average of around 79 minutes until a change was delivered, calculated over 30 days. According to the DORA report 2024, that is the highest level for this one metric, for which less than a day is enough.

You should not read too much into it. Here, one person works with AI on small applications, and that can only be compared with a software team to a limited extent. Also, the measurement only starts once a change has been accepted, and it ends when the delivery has been approved. The time before that and the last few minutes until the new version answers are missing. And the numbers are updated only once a day, which is enough for a trend.

**What I take away from this:** A public metric needs a decision that depends on it, a reference period and a value to compare it with. Outcome KPIs such as availability, lead time for changes or answer quality belong up front, technical metrics belong in the monitoring. And next to a benchmark belongs a note on what the comparison is good for and what it is not.
