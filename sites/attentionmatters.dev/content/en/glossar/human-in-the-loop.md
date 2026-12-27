---
title: "Human in the loop"
seoTitle: "What does human in the loop mean in AI?"
description: "Human in the loop means that a person has a say at a defined point in an automated process. They do not need to check every result."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
sourceHash: "e13d543d0fc20747"
machineTranslated: true
---

Human in the loop means that a person takes part in the decision at a defined point in an automated process and so influences the outcome. For example, they can approve a rule, correct a result, or take on the unclear cases. They do not need to check every single result to do that.

An apple sorting machine, for example, spots a dark patch but cannot be certain whether it is a bruise. It sets the apple aside, and a person looks at it and decides where it should go. The machine sorts all the clear cases on its own.

In klarflux, software that preselects job ads, the architecture places the decision earlier, at the rules. If a new rule is proposed, it is meant to apply only [once the user has approved it](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md). The software can then apply it to future ads without the user checking each one.

A trial run answers a different question: what would a filter exclude? The filter runs alongside as a trial before its decisions have any effect. With approval, by contrast, a person decides whether a rule should apply at all. That is no guarantee of correct results, because a person can also approve a rule that is not suitable.
