---
title: "A quality standard for all projects"
seoTitle: "Quality goals you can check with AI agents"
description: "An AI agent cannot hit “good quality”, and nobody can check it. How a goal becomes a scenario, a measure and a threshold."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "53e678c391237a43"
machineTranslated: true
---

## Context

An agent cannot hit a target that is not written down anywhere. In my projects fruehlux, WuffChat and klarflux, Claude writes the code, and automated checks control every change. But a look at all three showed: none of the projects said which properties matter most, and only here and there how to recognise them.

## Approach

A quality goal needs a measure and a place where it is checked. In construction nobody says “the stairs should be safe” either. The building regulations name a load they have to bear, and someone verifies it. That is how we wrote down the quality goals ([ADR-0016](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0016-quality-baseline-across-projects.md)). Each consists of four parts: a situation, a measure, a threshold and the place where it is checked.

An example from WuffChat, my chatbot for dog owners. Measure and threshold come from [ADR-005](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md):

| Part | Answer quality |
| --- | --- |
| Situation | An owner describes a behaviour, the chatbot explains it from the dog’s point of view |
| Measure | Share of criteria met in a {{< g "testset" >}}test set{{< /g >}} |
| Threshold | at least 85%, and defined edge cases must pass without exception |
| Check | graded by a language model with spot checks by me, not built yet at this point |

The last row is intentional. A goal without an automated check explicitly counts as a gap and so stays visible.

Every project sets goals of its own. For the platform fruehlux, security comes first, for klarflux what counts is that nothing suitable gets lost. In addition, the decision requires the same basic set of checks for all three, for example for known vulnerabilities in third-party software we include. It is not built in everywhere yet. A ready-made template for all projects would have been cleaner, but the rules still change too often for that.

## Result

fruehlux and WuffChat got their goals on the same day, klarflux is to follow. Several of them are still marked as gaps, and some thresholds are proposals that I have yet to confirm. The price is more documents that have to be kept up to date.

Even when all values are reached, that is no guarantee of good software. Only what someone considered important beforehand is measured.

**What I take away from this:** Only a scenario, a measure and a threshold turn a quality goal into something AI agents and people can be measured against alike (quality attribute scenario). It also needs the place where it is checked, and where that is missing, the goal says so openly.
