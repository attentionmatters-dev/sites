---
title: "Weigh three times instead of once"
seoTitle: "How to test an AI that does not always answer the same"
description: "A language model does not answer the same way every time. How a quality gate compares several runs with the measured variation instead of one."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "f031538873c5d47c"
machineTranslated: true
---

## Context

A test that turns red although nobody has changed anything no longer tells you anything about a change. That is exactly what happened with klarflux, a piece of software that collects job adverts and pre-sorts them with AI. Its AI steps are checked against invented adverts for which the correct result is known. One step, for example, assesses whether a job suits the user.

Until now, this {{< g "evaluation" >}}evaluation{{< /g >}} ran once and compared the result with a fixed limit of 80 percent. On two days it was red although the code was unchanged: once the results for two cases were missing; another time, a single answer meant to assess several cases at once broke off midway, leaving nine cases without a valid result. On top of that, a language model does not answer the same way every time, and we did not know how much it varies. It was like bathroom scales that show something different every time: if you only weigh yourself once, you sometimes get a fright for no reason.

Without a reliable signal, we could not judge changes to the AI steps. The protection against manipulated adverts, for example, had to wait.

## Approach

First we [measured how much the results vary](https://github.com/attentionmatters-dev/klarflux/pull/259). Each of the four AI steps ran ten to fifteen times without us changing anything. In 15 runs, the assessment of whether a job suits the user got 12, 13 or 14 of 15 cases right. It was always the same few borderline cases that it got wrong.

The new {{< g "quality-gate" >}}quality gate{{< /g >}}, the check a change has to pass, builds on this and works like weighing yourself: measure several times and take the middle value. Each step runs three times. The middle run, the median, has to be at least as good as the worst run from the measurement, here 12 of 15. That happens to match the old 80 percent, but now it is measured. A single run may be below it, as long as the middle one reaches the limit and there is no serious error. If the middle one is below it, the check fails. That does not prove a regression, but it is a reason to investigate.

Two errors are not balanced out by any average: a suitable job being sorted out, or the AI detecting an exclusion reason that does not exist. Both would hide a good job from the user, so the check then fails in any case. An answer that is still missing after asking once more also makes it fail. But it is counted separately from wrong answers, because a technical error may be behind it.

## Result

In two control runs without a change, the check stayed green. The summary now also shows which cases vary, and the waiting change could then be judged.

One limit remains: 6 to 17 cases per step are few, and small deteriorations can get lost in the normal variation. The check protects against clear regressions. It does not show how good klarflux is with real adverts.

**What I take from this:** The output of a language model is not deterministic, so a single run against a fixed threshold is not a reliable test. What turns such a flaky test into a robust quality gate is a measured baseline of the normal spread, the median over several runs, and error classes that fail regardless of any percentage.
