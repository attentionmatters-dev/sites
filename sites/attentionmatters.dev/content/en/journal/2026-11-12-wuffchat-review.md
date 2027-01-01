---
title: "A review before the rebuild"
seoTitle: "What to clarify before rebuilding an application"
description: "Before an application is rebuilt, an honest look back pays off: what held up, what did not, and what has already failed once? An example."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "f1516f91918d07ce"
machineTranslated: true
---

## Context

If you rebuild an application without looking back first, you easily build the old mistakes in again. With WuffChat, my chatbot for dog owners, that risk was high. Version 2 was online in 2025, but it followed a hard-coded conversation flow. A first attempt at version 3 was meant to solve this with a self-built agent logic, and I abandoned it in summer 2025.

With an old house, a surveyor first walks through what is there before anyone draws the new plan. That is exactly how I wanted to begin the new attempt.

## Approach

That I would [build anew instead of repairing version 2](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-001-rebuild-in-dogbot-repository.md) was already settled. Even so, the work began not with code but with a look back at version 2. It answers three questions:

- **What held up?** A conversation from start to finish, and answers that came from our own knowledge base.
- **What did not?** If an answer did not fit the expected step, the conversation went round in circles. Nobody measured whether the explanations were good. And there were no real users, I was the only one testing.
- **Why did the last attempt fail?** One reason was this: the agent understood the name, breed and concern, but did not tick them off as done and therefore kept asking for the same details.

Where possible, the review points to the place in the old code. Claude wrote it and put open points to me as questions instead of guessing, for example whether there had been real users.

## Result

On the same day we wrote down the first six architecture decisions as {{< g "adr" >}}ADRs{{< /g >}}. I had made them two days earlier, and the review supplies the evidence. Because the fixed flow made the conversation rigid, [the model is to lead the conversation in future](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-002-model-leads-the-conversation.md), and the code only sets hard limits, for example on the length of a message. Because nobody measured quality, [a {{< g "testset" >}}test set{{< /g >}} becomes the yardstick](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md). Working rules for the AI and an automated check of every change came on top.

Whether version 3 will be better for it, I do not know on this day. The review only shows which mistakes I am aware of and what I want to do differently.

**What I take away from this:** Before a rebuild comes a retrospective that names its evidence: what was achieved, what was not, and why earlier attempts failed. It becomes useful when every lesson learned leads to a decision or a test criterion, and architecture decision records capture the experience behind it.
