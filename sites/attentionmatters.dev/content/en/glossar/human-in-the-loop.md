---
title: "Human in the Loop"
seoTitle: "What does human in the loop mean in AI?"
description: "Human in the Loop means that a person makes a decision at a fixed point in an automated process. They do not need to check every result."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
sourceHash: "42d2a1eeabda2856"
machineTranslated: true
---

Human in the Loop means that a person helps make the decision at a fixed point in an automated process, and so influences the outcome. For example, they can approve a rule, correct a result, or take on the unclear cases. They do not need to check every single result to do that.

An apple sorting machine, for example, spots a dark patch but cannot be certain whether it is a bruise. It sets the apple aside, and a person looks at it and decides where it should go. The machine sorts all the clear cases on its own.

In klarflux, my application for job searching, my decision comes in earlier, namely with the rules. If a change is suggested, [I first have to approve it](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md) before it affects future job adverts. The software then handles the comparison of the adverts with the approved exclusion criteria.

The {{< g "shadow-mode" >}}shadow mode{{< /g >}} answers a different question: what would a filter sort out? There it runs alongside as a test before its decisions have any effect. In klarflux, I also approve changes to the rules myself afterwards. Approval is no guarantee of correct results, because a person can also approve a rule that is not suitable.
