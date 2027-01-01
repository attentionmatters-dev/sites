---
title: "LLM-as-a-Judge"
seoTitle: "What is LLM-as-a-Judge? Explanation with an example"
description: "In LLM-as-a-Judge, a language model evaluates another model’s answers against fixed criteria. Why human spot checks are part of it."
match: ["LLM-as-a-Judge"]
sourceHash: "d3f4735fe262304c"
machineTranslated: true
---

In LLM-as-a-Judge, one language model evaluates another’s answers. It is given the whole conversation and a list of criteria, and decides for each criterion whether it is met, with an explanation. This makes it possible to check many answers in a short time, which would take a very long time by hand.

It is similar to judges in gymnastics, who assess according to a rulebook. There too, the score depends on how clearly the rulebook says what counts as a mistake.

One example from WuffChat, a chatbot for dog owners: one criterion required it not to repeat stock phrases. The evaluator therefore counted even short phrases like “If you like” as a violation. Only when a person checked some of these judgements did it become clear that the criterion was too vague: it prohibited more than it meant to. Now only sentences repeated almost word for word, and questions that have already been answered, count. [The post about this]({{< relref "/journal/2026-12-09-wuffchat-strenger-bewerter" >}}) shows how much the figures changed as a result.

Such an evaluator is neither neutral nor infallible. It can be too strict, too lenient, or judge differently from one run to the next. That is why human spot checks are part of the process. And each project has to तयermine for itself from what score an answer is good enough.
