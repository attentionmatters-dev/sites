---
title: "Measuring what klarflux does not show"
seoTitle: "Measuring recall: how do you find what an AI has missed?"
description: "If you only check what an AI selected, you do not see its gaps. How an independent sample helps to check recall and shows where gaps arise."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "stichprobe"]
sourceHash: "bf6644099e3251ff"
machineTranslated: true
---

## Context

If you only check what an AI has selected, you learn nothing about what it has missed. This side of quality is called {{< g "precision-und-recall" >}}recall{{< /g >}}: the share of suitable results that were actually found. In klarflux, a piece of software that collects and pre-sorts job adverts, the user sees the selection and can say whether it fits. An advert that was wrongly filtered out or never found stays invisible, so the user cannot miss it either.

It is like a fishing net: the catch shows what got stuck in the net. What slipped through the mesh or swam past it is only known to those who also look somewhere else.

Our tests do not help here. With every change to a prompt or model, the AI steps run against [invented adverts](https://github.com/attentionmatters-dev/klarflux/blob/main/CONTRIBUTING.md#evaluation) whose correct assessment is known. That protects against regressions, but says nothing about what is missing from the real job market.

## Approach

That is why we built a [recall probe](https://github.com/attentionmatters-dev/klarflux/pull/286). It needs a comparison that does not come from klarflux itself: in a session of its own, Claude looks for open adverts that would be suitable, on set job boards and with set searches. The user approves which ones these are, and the list only changes with their consent, so that the probes can be compared.

Code then does the matching. It checks whether klarflux knows the advert, and records for each gap where it arose. Either one of klarflux’s own steps filtered it out, for example the title rule or the location check, or it never reached klarflux. What to do next depends on this: in the first case we check the filter, in the second the source. Is the source missing altogether, or did it just not deliver?

## Result

This step puts the set-up in place, not yet a measurement. For each gap, we can see whether klarflux filtered the advert out or whether it never arrived. In the second case, we still have to find out why it is missing. This does not tell us how high the recall of klarflux is, because the probe counts finds and does not calculate a share.

The probe is not complete either. It only finds what is listed on the set pages and what Claude recognises as suitable.

**What I take from this:** precision can be checked on the selection itself. Recall needs an independent reference, a sample that has not passed through the same filter. It becomes useful when it is also clear for each gap where it arose.
