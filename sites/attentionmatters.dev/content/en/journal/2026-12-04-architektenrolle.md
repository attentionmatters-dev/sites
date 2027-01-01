---
title: "From craftsperson to architect"
seoTitle: "AI agents write the software: who stays in control?"
description: "If you approve every step of an AI agent, you become the bottleneck. Which decisions stay with people and what automated checks take over."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "71edd7eb6e5672bf"
machineTranslated: true
---

## Context

If you approve every step, you become the bottleneck yourself. That is how we have worked so far in fruehlux, my cloud platform: every step Claude took waited for my approval, and I merged every change myself.

Admittedly, I also approved details that I was not able to judge at all. That was not real control, only a feeling of it. The decisions that really shape a platform, on the other hand, got no more attention than a changed line.

## Approach

On a building site, the architect does not check every brick either. They draw the plan and judge whether the building matches it. Following this model, we have divided up who controls what ([ADR-0013](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)).

**What stays with me** is the goal and frame of every task, every architecture decision before anything is built, and in the end the judgement whether the result fits. Changes that cause running costs, that could lose data or that report a raised risk also wait for my approval.

**Automation takes over** what can be checked unambiguously. Every change has to pass CI, that is, technical controls and security checks. If everything is green and none of the cases above applies, it is to be merged without me in future. Fixed limits like these are called guardrails.

**The agent has to speak up** when a change noticeably increases, for example, the operational risk, the attack surface or the maintenance effort. I cannot list every risk in advance, so the duty also covers those nobody has thought of.

## Result

The division is decided. Whether it proves itself remains to be seen, and it has its price: I no longer see every change before it is merged. More depends on how precisely I describe goal and frame.

Because even a good frame has gaps, three things are planned to make them visible: a regular comparison between the code and the actual infrastructure (drift detection), an alert in operation and a short summary every week. Every gap found is to become a new check.

And an architect has to be able to explain the building. So for every building block I want to know which problem it solves, why this one and not the alternative, where its weaknesses are and how you notice that it fails.

**What I take away from this:** When AI agents develop the software (agentic engineering), a clear separation is needed: people decide about goals, architecture and risks, and a {{< g "quality-gate" >}}quality gate{{< /g >}} controls what can be checked unambiguously. A duty to report connects the two, because some changes pass every check and still belong on a person’s desk.
