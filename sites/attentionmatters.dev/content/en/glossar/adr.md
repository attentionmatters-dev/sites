---
title: "Architecture Decision Record (ADR)"
seoTitle: "What is an architecture decision record (ADR)?"
description: "An architecture decision record (ADR) keeps an architecture decision with its context, alternatives and consequences, even after it has been superseded."
match: ["ADR", "ADRs"]
sourceHash: "785fb43f5d313be4"
machineTranslated: true
---

An architecture decision record, ADR for short, is a short document about a single architecture decision. This means decisions that shape the structure of a system for the long term, for example which service stores the data. It says what the situation was, which options were available, what was decided and which consequences this has, including the unpleasant ones.

You can think of an ADR as the minutes of a town council meeting. Anyone who asks years later why the road has only one lane finds not just the decision there, but also the reasons.

A proposal is not yet a decision. That is why every ADR has a status, for example proposed, accepted or superseded. In my projects an ADR only counts as accepted once I have approved it. Only then is it implemented.

The content of an accepted ADR is no longer rewritten. If the situation changes, a new one supersedes it, and the old one gets a reference to it. One example is the [change of hosting and language model at WuffChat](/en/journal/2026-12-08-wuffchat-kurswechsel/).

Not every decision needs an ADR. It is worthwhile when the decision is hard to reverse, affects several parts of the system or will make someone ask for the reasons later.
