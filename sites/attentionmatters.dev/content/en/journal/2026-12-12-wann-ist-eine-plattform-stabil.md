---
title: "When is a platform stable?"
seoTitle: "Production readiness: when is a platform ready?"
description: "“Stable” is a feeling as long as nobody writes down what it means. Which testable criteria show that a platform is ready for operation."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "1a8e8f0df1025580"
machineTranslated: true
---

## Context

“Stable” is a feeling as long as nobody writes down what it means. My websites and the chatbot WuffChat now run on fruehlux, my cloud platform. From the outside, that looks finished. But when all sites went down on 11 December after a planned rebuild, no alert warned me. I only noticed it from a certificate warning in the browser.

## Approach

Whether a platform is ready can be checked with a list. When a house is built, that is the final inspection: nobody asks whether the house feels finished, you go through it together point by point. In software operations, such a list is called a production readiness review.

There were three options. We could simply have called the current state stable, but the unnoticed outage spoke against that. We could also have built a second environment and further safeguards first, which would have been too much at once for a small platform. I decided on the way in between: a {{< g "release-candidate" >}}release candidate{{< /g >}} with criteria that can be verified. The most important ones describe what must then be true:

- **Reachable:** Every address answers with a valid certificate, 99 per cent of the time, measured from the outside.
- **Noticed:** I learn of an outage within 15 minutes.
- **Recoverable:** A rebuild from scratch brings all sites back within an hour, without values copied by hand.
- **Rehearsed:** There must be instructions for every alert, a {{< g "runbook" >}}runbook{{< /g >}}, and at least one exercise with a deliberately introduced fault must have taken place.

99 per cent sounds like a lot, but it allows for a good seven hours of downtime a month. With a single server, I cannot seriously promise more. It is a target and not a guarantee, in technical terms a service level objective, or SLO for short.

## Result

The list is in place, but it has not been met yet. [Our roadmap](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/roadmap.md#release-candidate-1) describes the way there. Above all, monitoring with alerts, the emergency exercise and a rebuild without manual steps are missing.

Once there is evidence for every point, I sign off the state, and it becomes the release candidate. After that, only bug fixes go into the platform for 14 days, new versions of the applications are exempt. If it goes through this time without a serious incident, it becomes version 1.0. If one happens, there is a new candidate after the fix, and the period starts again.

**What I take away from this:** A production readiness review turns “stable” into a statement that can be tested, and recovery belongs in it just as much as availability. A service level objective must suit the architecture, and only a trial period shows whether the criteria hold up in operation.
