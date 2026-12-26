---
title: "Human in the loop"
seoTitle: "What does human in the loop mean in AI?"
description: "Human in the loop means that a person has a say at a defined point in an automated process. They don't have to check every result."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
sourceHash: "0000000000000000"
machineTranslated: true
---

Human in the loop means that a person takes part in the decision at a defined point in an automated process and so influences the result. They might approve a rule, correct a result or take over the unclear cases. They don't have to check every single result.

Say a machine that sorts apples finds a dark spot but can't tell whether it is a bruise. It sets the apple aside, and a person looks at it and decides where it goes. The machine sorts all the clear cases on its own.

In klarflux, the application I use for my job search, my decision comes earlier, at the rules. If a change is proposed, [I have to approve it](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) before it affects future postings. The software then compares the postings with the approved exclusion criteria.

Shadow mode answers a different question: what would a filter exclude? The filter runs alongside as a trial before its decisions have any effect. In klarflux, I still approve changes to the rules myself after that. My approval doesn't guarantee correct results, because a person can approve an unsuitable rule too.
