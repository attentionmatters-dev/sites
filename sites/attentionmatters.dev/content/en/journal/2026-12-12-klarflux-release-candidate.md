---
title: "Almost done, and the next gap the very same day"
seoTitle: "Limiting AI costs: a budget cap for LLM calls"
description: "A budget cap limits the AI costs of an application. What it counts, what keeps running at the limit, and why it says nothing about the value of the spending."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "c18cffbbf9c8ec78"
machineTranslated: true
---

## Context

In an application with a language model every call costs money, and a limit per task says nothing yet about the total at the end of the month. Until December that was also the case at klarflux, software for the job search. Each step had its own limit per run, and the month as a whole was bounded only by the limit at the provider. klarflux itself did not know that limit.

klarflux was therefore meant to know its limit itself and deal with it in an orderly way, even before the first {{< g "release-candidate" >}}release candidate{{< /g >}}.

## Approach

On 9 December, we added a [budget cap for the month](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/budget.py). It works like a household ledger: before each run klarflux adds up the AI costs that the previous runs of the calendar month have recorded. All steps that call a model share the rest, and it is checked again before every batch, that is, every request covering several jobs. From 80 percent on, the summary of the run shows the consumption.

When the cap is reached, klarflux does not stop. It keeps collecting new jobs, takes over the user's decisions and continues the shortlist. Only the model is no longer asked, and the run counts as incomplete so that it is noticed.

The cap has limits. It works with the costs that klarflux itself records, not with the provider's invoice. A batch that is already running can still exceed it, but at most one per run. It also counts only regular operation and not the tests we use to evaluate the model. The limit at the provider therefore stays in place as an additional, independent safeguard. Even both together are no guarantee of a maximum amount.

## Result

On 11 December we prepared version `1.0.0-rc.1`, and on 12 December it was published. That same day a gap showed up that no budget finds. In the daily run, the assessment of whether a job fits the profile was lost for more than half of the jobs. The model always answers a whole batch at once. If that answer was longer than allowed, it was cut off, and klarflux could then not read a single assessment from the batch. It had been paid for all the same.

We fixed that on 12 December as well: there is now more room per job. If an answer is cut off anyway, klarflux keeps the complete entries and later asks again only for the rest.

**What I take away from this:** A budget belongs over all LLM calls in operation, not just on the single step, and it has to be settled beforehand what keeps running without the model (graceful degradation). The budget does not show what the money achieved. That takes a second figure, such as the share of usable answers.
