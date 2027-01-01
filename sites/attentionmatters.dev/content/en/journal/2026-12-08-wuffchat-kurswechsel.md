---
title: "Two course changes in one day"
seoTitle: "Change an architecture decision without losing the old one"
description: "An architecture decision changes, and the old reasoning should survive. How a new ADR supersedes the old one, shown with two examples."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "aed19cd2968c57ac"
machineTranslated: true
---

## Context

When an architecture decision changes, it is tempting simply to edit the old document. But then nobody knows later why it was once different.

For WuffChat, my chatbot for dog owners, two such changes came up on 8 December. In November we had recorded that it would run at the provider Scalingo and use a language model from Anthropic. Since then I had come to want my applications on my own platform, fruehlux, and for the language model I decided on OpenAI.

## Approach

We keep such decisions as {{< g "adr" >}}ADRs{{< /g >}}, and the rule for them is the same as for a ship’s log: an old entry is not overwritten. Whoever changes course adds a new one.

For hosting this means: [ADR-007](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) supersedes ADR-004. The new document says what changed about the goal, which three options there were and what the choice costs. WuffChat now depends on fruehlux being ready in time, and on that day it still lacked a way to deliver an application from another repository.

The same rule applies to the language model: [ADR-008](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) supersedes [ADR-006](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-006-runtime-model-anthropic-claude.md). The new entry is shorter here and mainly names the consequences, for example that development and operation now depend on two different AI providers. Only the status of the old ADR changes. It now says “superseded by ADR-008”, and the reasoning and consequences of the time stay readable.

The new ADR alone is not enough. For the language model, the working rules for the AI and the requirements for operation still named the old choice as well. We adjusted both in the same step.

## Result

Neither change needed any rework on the code, because there was no application code yet. Later that would probably have been different. It then matters all the more that someone can look up which reasons once applied and which of them have gone.

This does not say that the new decisions are better. The ADRs only record what was known when I decided.

**What I take away from this:** A changed architecture decision gets a new ADR that supersedes the old one and refers to it. It should name the trigger, the alternatives and the uncomfortable consequences too. The same pull request, that is, the same package of changes, also adjusts the places where the old decision still stands as a rule.
