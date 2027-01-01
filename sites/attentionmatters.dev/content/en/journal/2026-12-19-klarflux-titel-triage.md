---
title: "Can an AI judge a role from its title?"
seoTitle: "AI guardrails: when an AI should not decide"
description: "Without the text of an advert, an AI has no basis for a judgement. Why the guardrail for this belongs in the code, and who decides instead."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
sourceHash: "bd87fbb81e0ab29e"
machineTranslated: true
---

## Context

An AI should not judge when it lacks the basis for doing so. But you cannot rely on it to notice that by itself. It needs a guardrail.

klarflux is a piece of software that collects job adverts and has an AI assess whether a role suits the user. Some sources only provide the title, such as email alerts from job boards, and klarflux does not always find the text that goes with it. In the results of one week, we saw that the AI had assessed such adverts anyway and filtered out many of them, including some whose title matched the search profile.

That is like judging a book by its cover. The prompt even forbade it: the AI was not to infer any requirements from the title alone. The small model simply did not stick to that.

## Approach

So we did not keep working on the prompt, but divided up the tasks differently. Whether an advert has a text is not a matter of judgement but a fact, and code can check facts reliably. This follows a [principle of klarflux](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md): fixed procedures are in the code, the AI only provides judgements. Since then, it no longer has a say in adverts without a text.

That raises the question of what happens to these adverts. First come fixed rules for which the title and the other details are enough, such as the location. What is left goes into a daily title triage: the user goes through the list, opens each advert through its link, reads it there and decides. Because the same applies to the user: a good title does not yet prove that the role is a fit.

If klarflux does find the text later, the AI may judge.

## Result

A figure in the log of every run shows whether the boundary holds: it counts adverts without a text that received an effective assessment from the AI. Its target is zero, and any other value is reported as a finding.

The decisions from the triage are saved. If a pattern repeats itself, it is meant to become a proposal for a new rule. The rule does not take effect by itself, because the user has to approve it first. The price of this solution is the user’s time: what the AI no longer filters out is now looked through by a person.

**What I take from this:** a ban in the prompt is a request, not a guarantee. Whether the conditions for a judgement are met belongs in the code, as a guardrail. And for the cases where they are not, there needs to be a defined path to a person, in other words a {{< g "human-in-the-loop" >}}human in the loop{{< /g >}}.
