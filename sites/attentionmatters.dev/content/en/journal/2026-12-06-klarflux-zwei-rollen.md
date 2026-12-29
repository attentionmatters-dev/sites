---
title: "Two pairs of eyes see more than one"
seoTitle: "Can an AI review its own writing?"
description: "The same language model can write and review if the two roles have separate contexts. How klarflux solves this and where the limit is."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "generator-critic", "review"]
sourceHash: "bccaf813a50249a7"
machineTranslated: true
---

## Context

More rules do not make a text better if the same pair of eyes writes and checks it. klarflux is software that, among other things, drafts documents to match a job ad. This is done by a Claude skill, a set of instructions that the AI follows step by step. Until now, a single session gathered everything, wrote the text and, at the end, checked its own work.

This showed two weaknesses. The texts liked to tell a nice story instead of starting with the task in question. And whether they matched the ad was only checked at the very end, when the drafts were already finished.

## Approach

We therefore split writing and reviewing into two roles, each with its own instructions and a fresh context. It is like giving a text to a colleague: they read what is on the page, not what I had in mind when I wrote it.

Both roles get the same short briefing. It is prepared beforehand, and the user confirms the three or four key requirements in it. The writing role works only with this briefing and states for every claim which entry it relies on in the experience inventory, a collection of facts together with their limits. The [reviewing role](https://github.com/attentionmatters-dev/klarflux/blob/main/.claude/skills/draft-application/recruiter.md) checks whether every key requirement is covered and every claim is backed by evidence.

Whatever can be improved with the existing facts goes back to the writing role at most twice. If a fact is missing, it is not invented; the user is asked for it.

## Result

The user now sees a draft only once it has been reviewed. Whether this means less rework is a hypothesis and has not been measured yet.

One limit remains: both roles are taken by the same model. Only the context is separate, and if the model fundamentally misjudges something, it can miss it both when writing and when reviewing. The final check and the decision whether a text goes out therefore stay with a human ({{< g "human-in-the-loop" >}}human in the loop{{< /g >}}). Strictly speaking, that makes three pairs of eyes.

**What I take from this:** A generator-critic pattern separates the context of writing and review, so that the review reads without bias. A short briefing gives both roles the same standard, and evidence for every claim makes the review traceable.
