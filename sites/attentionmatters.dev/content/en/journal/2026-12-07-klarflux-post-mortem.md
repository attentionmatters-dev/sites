---
title: "A post-mortem on technical debt"
seoTitle: "Technical debt with AI agents: a post-mortem"
description: "A small feature turned into 13 pull requests, partly because copied code was left lying around. Why refactoring needs a goal you can check."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "ddfa3af730732055"
machineTranslated: true
---

## Context

klarflux, an AI-supported application for the job search, was meant to learn one small check. It turned into 13 pull requests, that is, separate packages of changes, in about four hours. Several sessions worked side by side, the overview was lost, and one change deviated from what I had ordered without anyone asking me first. Nothing went down, but the day was worth a {{< g "post-mortem" >}}post-mortem{{< /g >}} to me.

## Approach

A good part of the effort came not from the new check but from old, copied code. That showed when we looked for causes and not for someone to blame. Every AI step had been created in a session of its own, and each new one began as a copy of the previous one. As a result some parts existed up to four times, and a further step had to touch many places.

This was not new. A code review four days earlier had found the copies and recommended merging them before the next AI step. That did not make it into the planning.

I had assumed that regular tidying was agreed, and it was not. It is like a shared flat without a cleaning rota: everyone only puts their dishes down for a moment, and at some point there is no clean plate left. “We’ll tidy up more often” does not help much either, because nobody can say when it is done.

## Result

We tidied up on the same day. It even brought a real defect to light: two of the copies lacked a setting that the others had.

More important is what now counts as a signal ([principle D1](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/product/principles.md)): the same logic exists in a third place, a module, that is, a file with code, has more than 300 lines, or one change touches more than two modules. If one of these occurs, tidying up comes before the next extension in that place. It is done when the signal has disappeared.

For now this is an instruction. So that it does not get lost again, the automated check (CI) is meant to show such signals on every pull request. In addition, only one session is to build at a time, and whoever wants to deviate from a requirement is to ask first.

This is the experience from one project and one day. Whether the signals are well chosen remains to be seen.

**What I take away from this:** With AI agents, refactoring should be a task of its own with an end state you can check, for example “this logic exists only once”. Measurable thresholds for duplicates and module size show when it is due, and findings from a code review belong in the planning of the next story.
