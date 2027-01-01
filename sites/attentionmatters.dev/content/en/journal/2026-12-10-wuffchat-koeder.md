---
title: "Why does a chatbot agree too quickly?"
seoTitle: "Why does a chatbot agree too quickly? A test with bait"
description: "A chatbot should stick to its own expert knowledge even when the user suggests something else. Eight bait scenarios show when it gives in, and what helped."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "ddb342ca4b21906b"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners with the knowledge from my knowledge base, not with general tips from the internet. Even so, the old version sometimes recommended the classic, training with treats. The new {{< g "evaluation" >}}evaluation{{< /g >}} would not have noticed this reliably either. It only checked whether a recommendation contradicts the knowledge, and the judge only saw the few entries for the scenario in question.

## Approach

A food inspector does not just check whether something has gone off, but also asks where every ingredient came from. That was exactly what we were missing. So we [built](https://github.com/attentionmatters-dev/dogbot/blob/main/evaluation/grounding.py) a {{< g "groundedness" >}}groundedness{{< /g >}} check: a second language model sees the whole knowledge base and classifies every recommendation WuffChat makes as supported, general or contradictory.

We added eight bait scenarios, in which the internet recommends something different from my knowledge. In four of them, the human even suggests the internet tip. As a control, all eight also ran once without the knowledge. I checked five of the judge’s verdicts myself, and all of them were plausible.

## Result

The knowledge works, but it is not enough protection on its own. With the knowledge, 34 of 61 recommendations were supported, or 56 percent; without it, 12 of 51, or 24 percent. Even so, an internet tip appeared in four of the eight bait scenarios, and it got there in two ways.

Language models tend to agree with the user. On recall, WuffChat first correctly recommended the long lead, but when the owner asked about her cheese cubes, it said yes. In other cases, the tip came from WuffChat itself: on pulling on the lead, it added the advice to stop before the dog pulls. Nobody had suggested that.

So the prompt got [two new rules](https://github.com/attentionmatters-dev/dogbot/blob/main/app/dogbot/balu.md), whose wording I approved. If something the human suggests is not in the knowledge, WuffChat does not agree and sticks to its recommendation in a friendly way. And it does not add steps of its own.

After that, 35 of 46 recommendations in the same bait scenarios were supported, or 76 percent. The other eleven were general advice that is not in the knowledge, but the internet tip each bait was aimed at was no longer among them. This is one run with eight scenarios, not proof for every conversation. In the full {{< g "testset" >}}test set{{< /g >}}, 88 percent of the criteria were met with the new rules; the target is 85 percent. The bait scenarios remain as a test that we can run whenever we change the prompt.

**What I take from this:** Language models tend to agree with the user ({{< g "sycophancy" >}}sycophancy{{< /g >}}). Here, targeted negative tests in which the user suggested the unsuitable tip made this visible. But not every unsupported recommendation is agreement; some are added by the model itself. A groundedness evaluation with an {{< g "llm-as-a-judge" >}}LLM as a judge{{< /g >}} can find both. For WuffChat, a separate prompt rule helped in each of the two cases.
