---
title: "Evaluation"
seoTitle: "LLM evaluation explained: what the score tells you"
description: "What is an evaluation for language models? Fixed test cases, fixed criteria and a result you can compare. What the score tells you and what it does not."
match: ["Evaluation"]
sourceHash: "0fd0cc50090f9114"
machineTranslated: true
---

An evaluation measures in a repeatable way how well an AI system does its job. It consists of defined test cases, fixed criteria for a good answer and a result that can be compared across several runs. A single try is not enough, because a language model does not always give the same answer to the same question.

It is like a wine tasting with a scoring sheet. If you only sip once, you get an impression. If you taste several glasses with a fixed sheet, you can say whether the new vintage does better by these criteria.

Two common approaches are:

- **Offline evaluation:** The system runs against a fixed {{< g "testset" >}}test set{{< /g >}}, usually before a change is adopted. If a score below the threshold holds up the next step until it is fixed or explicitly approved, this becomes a {{< g "quality-gate" >}}quality gate{{< /g >}}.
- **Field evaluation:** Real cases from live use are checked. This shows whether the quality holds up there.

What a score means depends on what was counted. WuffChat, the chatbot for dog owners, once reached 88 percent: across two runs, 287 of 326 criteria checked were met. That does not mean that 88 percent of all answers are correct. What the test set does not ask, the evaluation does not measure either. Often a second language model assesses the answers. Then a human should check a sample as well, because the judge can be wrong too.

How an evaluation leads to a decision is shown by the [comparison of two ways to give a chatbot its knowledge]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}}).
