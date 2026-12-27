---
title: "Who decides what the AI stops showing me?"
seoTitle: "Human in the loop: who approves an AI's rules?"
description: "Should an AI turn a rejection into a rule on its own? For klarflux, we decided against it: rules need approval, with a human in the loop."
date: 2026-12-24
publishDate: 2026-12-30T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "human-in-the-loop", "llm", "feedback", "regeln"]
sourceHash: "fed5eea3d1c1a047"
machineTranslated: true
---

## Context

An AI that preselects suggestions could learn from every rejection. If someone turns down a suggestion today, should it leave out all similar ones tomorrow? To do that, it would need to know why the suggestion was rejected.

Imagine a restaurant worked like that: I send the fish back once, and on my next visit there is no fish on my menu at all. Perhaps the sauce was just too salty. No one has told me anything, and the menu does not show me what is missing.

When we developed klarflux, software that preselects job ads, we had to answer this question early on. Rules there help determine which ads a user gets to see at all.

## Approach

In November, we made an [architecture decision](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) on this: feedback may lead to proposals for rules, but they take effect only when the user approves them. So a single rejection is not yet a rule. That is a form of {{< g "human-in-the-loop" >}}human in the loop{{< /g >}}: a person has a say at a defined point.

The more convenient option would have been to adopt rules automatically and correct them later. We rejected that because the selection can then narrow without anyone noticing. After all, people can only correct what they notice.

Even an approved rule can exclude too much. The decision therefore provides for two safeguards: a small, labelled share of the suggestions is meant to lie outside the current rules. And if the number of suggestions drops significantly, klarflux is meant to warn the user and name the rules that exclude the most.

## Result

Under this decision, the user determines which rules apply and is meant to be able to look them up at any time. The price is that klarflux learns more slowly, because every new rule has to wait for approval. We accepted that deliberately.

This does not yet tell us whether the selection gets better. Approval is only meant to prevent a rule from applying without the user knowing about it.

**What I take from this:** Feedback on a single suggestion and a rule for all future ones are two different decisions. For me, human in the loop does not mean checking every result. A person approves the rule, and after that it is applied automatically.
