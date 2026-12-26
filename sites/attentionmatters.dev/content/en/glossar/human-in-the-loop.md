---
title: "Human in the loop"
seoTitle: "What does human in the loop mean in AI?"
description: "Human in the loop means that a person has a say at a defined point in an automated process. They don't have to check every result."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
sourceHash: "0000000000000000"
machineTranslated: true
---

Human in the loop means that a person takes part in the decision at a defined point in an automated process and so influences the result. They might approve a rule, correct a result or take over the unclear cases. They don't have to check every single result. Some people use the term more narrowly, only for processes in which a person confirms every decision.

On a sorting line for apples, a person sets the minimum size and decides that bruised apples are taken out. After that, the machine sorts on its own. Only when it can't tell whether a mark is a bruise does someone take another look. A person decides in both cases, but not about every apple.

In klarflux, the application I use for my job search, I decide on the rules. [I approve](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) which exclusion criteria apply. The software then compares the postings with these criteria.

Shadow mode answers a different question: what would a filter exclude? The filter runs alongside as a trial before its decisions have any effect. In klarflux, I still approve the rules myself after that. My approval doesn't guarantee correct results, because a person can approve an unsuitable rule too.
