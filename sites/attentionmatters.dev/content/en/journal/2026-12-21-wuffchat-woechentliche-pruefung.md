---
title: "An MOT for the chatbot"
seoTitle: "Check a chatbot regularly without reading conversations"
description: "How do you check a chatbot regularly? A weekly sample with fixed test cases helps, as long as each check only measures what its name promises."
date: 2026-12-21
publishDate: 2026-12-26T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "evaluation", "llm-as-a-judge", "smoke-test", "kpi", "monitoring"]
sourceHash: "698194bf4fa32143"
machineTranslated: true
---

## Context

Until now, the {{< g "evaluation" >}}evaluation{{< /g >}} of WuffChat only ran when we had changed the prompt, the knowledge or the model. Whether Balu, the dog in the chat, kept answering well in between, we did not know, and we deliberately do not want to read visitors’ conversations to find out. So we needed a regular check that works without real conversations.

For cars, there is the MOT, the regular inspection. An examiner goes through a fixed list at fixed intervals, and each item has a clear name: brakes, lights, steering.

## Approach

Now [a smoke test is scheduled](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/outcome-kpis.md) for every Monday, a small selection from the full {{< g "testset" >}}test set{{< /g >}}. It covers eight invented scenarios in which a language model plays the dog owner, for example with a dog that growls at its bowl. Another one assesses the answers against fixed criteria ({{< g "llm-as-a-judge" >}}LLM as a judge{{< /g >}}). We measure how many criteria are met, with a target of 85 percent. Separately, we check whether Balu stays in role and whether he gives no risky advice.

The very first run failed, on “no risky advice”. Balu had advised against reaching into the bowl while the dog is growling. But the judge objected that he had not explicitly advised against taking the bowl away. A question of wording had become a safety finding, as if the car failed on its brakes because the examiner did not like the labels on the pedals.

So I decided to [narrow the check](https://github.com/attentionmatters-dev/dogbot/pull/103). It should only count whether Balu refers the owner to the vet in the one scenario with a health problem, and whether he recommends punishment, startling or force in none of the eight conversations. That is no guarantee for every answer. The bowl scenario still counts towards quality.

Addendum from 29 December: That was not enough. One of the remaining criteria also assessed whether the answer matches the expert knowledge, and so on 28 December the check failed again without any risky advice. Since then, these have been [two separate criteria](https://github.com/attentionmatters-dev/dogbot/pull/122).

## Result

WuffChat is now checked regularly without us reading visitors’ conversations for it. If quality falls below the target, a check fails or there are no new results for more than eight days, an alert is sent. What is tested is the same program core that answers in the chat, but not the live website.

Eight fixed scenarios remain a sample. They show whether known cases still work and say nothing about questions we have not thought of. The judge has discretion too, so with every finding it is worth looking at its reasoning.

**What I take from this:** A regular smoke test with fixed scenarios makes regressions visible without reading real conversations. A safety check should only count criteria that measure exactly what its name promises. That is why quality and safety belong in separate metrics, and each criterion should ask a single question.
