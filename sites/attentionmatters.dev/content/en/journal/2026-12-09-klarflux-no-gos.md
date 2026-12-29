---
title: "First with the driving instructor, then alone"
seoTitle: "Shadow mode: when may an AI filter start excluding?"
description: "An AI filter first runs in shadow mode. How a comparison with examples that were kept shows whether it may exclude items, and what stays checkable afterwards."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "ki-filter"]
sourceHash: "0f5c3b83759dbc5d"
machineTranslated: true
---

## Context

A filter may only start excluding things once it has shown how well it judges. What it wrongly leaves out is never seen by anyone again. In klarflux, software that pre-sorts job ads, a check compares what an ad strictly requires with what the user has ruled out, their no-gos.

It deliberately [started](https://github.com/attentionmatters-dev/klarflux/pull/217) in {{< g "shadow-mode" >}}shadow mode{{< /g >}}: it wrote down its results without changing the selection. It is like a learner driver who first rides along next to the driving instructor and says at every junction what they would do. They may only take the wheel once their answers are right.

## Approach

The check is split in two. A small language model reads only facts from the ad, such as the type of contract, and never sees the no-gos. The comparison is then made by ordinary code, traceable and testable. If a detail is missing, the result is "unclear", and that never leads to an exclusion.

In shadow mode, we compared the results with ads that a human had already decided on. The most important question was: would the check have excluded something that was kept? In two test runs this did not happen, and only then did I approve it for excluding ads.

## Result

Ads with a conflict now disappear from the selection, but not without a trace: they are kept in a separate list with the reason. I can only trust a selection if I can see what it leaves out. If the user has explicitly kept an ad, their decision always applies and not the filter's.

Two test runs guarantee nothing. They only show that the check would not have excluded any of the ads kept so far. That is why looking at the list of excluded ads remains part of the process after the filter is switched on. The model does not learn from any of this; what is measured is only whether it can be trusted.

**What I take from this:** A shadow mode in which an AI decision is first logged and compared with human decisions lowers the risk of switching it on. Separating LLM extraction from a deterministic rule makes the filter testable. The most important metric beforehand is wrongful exclusions, and afterwards it takes an override, meaning that the human decision comes first, and a list that can be checked.
