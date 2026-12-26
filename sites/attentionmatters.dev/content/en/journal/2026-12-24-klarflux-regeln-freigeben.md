---
title: "Who decides what the AI stops showing me?"
seoTitle: "Human in the loop: who approves an AI's rules?"
description: "Should an AI turn a rejection into a rule on its own? In klarflux, an exclusion criterion applies only once I have approved it: human in the loop."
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

An AI that preselects things for me could learn from every rejection. If I turn down a suggestion today, should it hide all similar ones from me tomorrow? To do that, it would need to know why I rejected it.

Imagine a restaurant worked like that: I send the fish back once, and on my next visit there is no fish on my menu at all. Perhaps the sauce was just too salty. No one has told me anything, and the menu does not show me what is missing.

In klarflux, the software I use for my job search, we had to answer this question early on. Rules there help determine which job ads I get to see at all.

## Approach

In klarflux, a rejection applies to a single job and is not yet a rule. My feedback may lead to proposals for rules, but they take effect only when I approve them. That is a form of {{< g "human-in-the-loop" >}}human in the loop{{< /g >}}: a person has a say at a defined point.

The more convenient option would have been to adopt rules automatically and correct them later. We [rejected](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) that because the search can narrow without anyone noticing. After all, I can only correct what I notice.

One example is the list of my exclusion criteria, for example on how much travel a job involves. Only the criteria I have approved count. klarflux then does the checking without me: a language model extracts what the ad says, and ordinary code compares that information with my criteria. Separately, the AI judges whether a role fits my search profile, and I have approved that profile too.

## Result

If an ad conflicts with a criterion, the job does not make it onto my shortlist. It then appears in a [separate list](https://github.com/attentionmatters-dev/klarflux/pull/258) with the reason. So I do not have to check every job myself, and I can still see why one is missing. A job is not filtered out if my latest decision was to keep it.

The price is that klarflux learns more slowly. On 24 December, we [replayed my earlier decisions about job ads](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/research/spikes/0016-learning-from-dismissal-reasons.md) to see how much work an automatic filter would have saved me. Every method we tested that would have noticeably reduced my workload would also have filtered out jobs I wanted to keep. That is why my rejections still do not turn into rules that apply without my approval.

**What I take from this:** Feedback on a single suggestion and a rule for all future ones are two different decisions. For me, human in the loop does not mean checking every result. A person approves the rule, the checking afterwards can run automatically, and a log shows which rule was applied.
