---
title: "Who decides what the AI no longer shows me?"
seoTitle: "Human in the Loop: Who approves the rules for an AI?"
description: "May an AI turn a rejection into a rule on its own? In klarflux, an exclusion criterion only applies after my approval: Human in the Loop."
date: 2026-12-24
publishDate: 2026-12-30T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "human-in-the-loop", "llm", "feedback", "regeln"]
sourceHash: "29a90944a3892ee5"
machineTranslated: true
---

## Context

An AI that sorts things for me in advance could learn from every rejection. If I turn down a suggestion today, should it keep all similar suggestions from me tomorrow? To do that, it would need to know why I rejected it.

Imagine a restaurant worked like that: I send back fish once, and next time there is none left on my menu. Perhaps the sauce was just too salty for me. No one told me anything, and from the menu I cannot see what is missing.

At klarflux, my job search application, we had to answer this question early on. There, rules help decide which job ads I get to see at all.

## Approach

At klarflux, a rejection applies to a single job and is not yet a rule. Suggestions for rules may well emerge from my feedback, but they only come into force when I approve them. That is a form of {{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}: a person makes the decision at a defined point.

The more convenient option would have been to adopt rules automatically and correct them later. We [discarded](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) that approach because it can quietly narrow the search. After all, I can only correct what I notice.

One example is the list of my exclusion criteria, such as travel percentage. Only the criteria I have approved count. klarflux then does the checking without me: a language model reads from the advert what is written there, and ordinary code compares that information with my criteria. Alongside that, the AI estimates whether a role fits my search profile, and I have also approved this profile.

## Result

If an advert conflicts with a criterion, the job does not make it onto my shortlist. It then appears in a [separate list](https://github.com/attentionmatters-dev/klarflux/pull/258) with the reason. So I do not have to check every job myself, and I can still see why one is missing. What I most recently wanted to keep is not filtered out.

In return, klarflux learns more slowly. We played through how much work an automatic filter would have saved me on 24 December [using my earlier decisions about job ads](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/research/spikes/0016-learning-from-dismissal-reasons.md). Every tested method that would have noticeably reduced my workload would also have filtered out jobs I wanted to keep. That is why my rejections still do not become a rule that applies without my approval.

**What I take from this:** Feedback on a single suggestion and a rule for all future ones are two different decisions. For me, Human in the Loop does not mean checking every result. A person approves the rule, the checking afterwards can run automatically, and a log shows which rule was applied.
