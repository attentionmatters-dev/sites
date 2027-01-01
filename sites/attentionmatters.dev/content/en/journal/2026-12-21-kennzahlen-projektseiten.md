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
sourceHash: "46fa87ec5082457c"
machineTranslated: true
---

## Context

Since the monitoring has been running, there have been dozens of readings for my projects: memory, response times, error rates, deliveries. Only a few of them were to go on the project pages of this website, as KPIs, that is, metrics by which you measure success. If you show all of them, nobody gets anything out of them any more.

A car solves the same problem. The dashboard shows speed, fuel level and a few warning lights. The many other values from the control unit are read by the garage.

## Approach

A number only goes up front if it says something about what reaches the user and if it can trigger a decision. It always comes with the period it covers and something to compare it with.

For fruehlux, my cloud platform, there are two:

- **Availability:** the share of successful checks per address in the last 30 days. Successful means that the address answers from the outside over HTTPS with a valid certificate. The target is 99 per cent. If the value is below that, we need to find out what is disturbing operation. Measuring only began on 20 December, so the window has hardly been filled yet.
- **Time to live** (lead time for changes): how long it takes on average from the change on the application’s main branch until its delivery is approved. This approximates the metric of the same name in the DORA report, an annual study on the performance of software teams, and does not cover the whole way into operation. If the number grows noticeably, delivery is the first place to look.

For WuffChat, it is to be the quality of the answers: the share of criteria met in a weekly {{< g "evaluation" >}}evaluation{{< /g >}} with fixed test scenarios, not in real conversations. The target is 85 per cent, and below that there is to be an alert. On 21 December, both are planned and not built yet. Then there are checks with a yes or no, for example whether the chatbot gives risky advice in the tests. That is a test result, not a guarantee.

[Everything else stays in the garage](https://github.com/attentionmatters-dev/fruehlux/pull/159), for example utilisation and error rates. These values help with finding a cause, not with judging from the outside.

## Result

The project pages now have a *Performance* section where these numbers are to appear as soon as they have been measured. A first analysis for fruehlux showed an average of around 79 minutes from the change until its delivery was approved, calculated over the preceding 30 days. For its strongest group, the DORA report 2024 gives less than one day. Our number is below that, but this is not a rating: the report forms its groups from four metrics and measures the whole way.

You should not read too much into it. Here, one person works with AI on small applications, and that can only be compared with a software team to a limited extent. Also, the time before a change is accepted and the last few minutes until the new version answers are missing.

**What I take away from this:** A public metric needs a decision that depends on it, a reference period and a value to compare it with. Outcome KPIs such as availability, lead time for changes or answer quality belong up front, technical metrics belong in the monitoring. And next to a benchmark belongs a note on what the comparison is good for and what it is not.
