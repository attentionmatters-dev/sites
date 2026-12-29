---
title: "Not just wanting, but being able"
seoTitle: "AI matching: check interest and ability separately"
description: "Matching should ask not only what someone wants, but also what they can do. Why a short profile is enough for that and a title is not sufficient evidence."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "matching"]
sourceHash: "dfe9c4aae06bf7a8"
machineTranslated: true
---

## Context

An option that sounds good is not yet one that fits. A good mountain guide therefore asks not only which tour someone wants to do, but also about their fitness and equipment.

klarflux is software that compares job ads with a user's profile. Its fit check, a small language model, had so far mainly asked whether someone wants a role. Whether they can also fill it was not considered. There was a second gap too: some ads are only available with a title, and even those could count as a fit although nothing was known about the requirements.

## Approach

The obvious step would have been to give the model everything that is stored about the user's experience. But that is a lot of text with many details that do not matter for this question. Instead, we added a short section on abilities to the profile, with three groups: what someone can do, what they are currently building up and what is missing. It is short enough for the user to check and approve in full.

If an ad strictly requires something that is missing and that is central to the role, it does not fit. What is only desirable or can be learned, on the other hand, never rules an ad out.

A title alone is never enough for "fits". Because this is a fixed rule and not an assessment, [the code enforces it as well](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/role_fit.py): if the model still answers "fits" without the text of the ad, the code turns this into "uncertain".

## Result

The fit check now answers two questions instead of one. To see whether this makes it too strict, we used a test set of invented ads, which we extended with cases where a mandatory requirement is missing and cases with merely desirable requirements. We ran the 19 test cases ten times, and in no run did it classify a suitable ad as unsuitable. However, one or two suitable ads per run were rated "uncertain", and a test set only shows what it contains.

For the {{< g "quality-gate" >}}quality gate{{< /g >}}, this result served at the time as the baseline for the next change.

**What I take from this:** Interest and ability are two questions, and each needs its own evidence. A short, checked competence profile in the prompt is good context engineering because it contains only what matters for the question. A fixed rule belongs in the code as a guardrail and not just in the prompt.
