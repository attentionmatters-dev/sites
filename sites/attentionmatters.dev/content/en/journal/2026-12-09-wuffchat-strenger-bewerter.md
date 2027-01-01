---
title: "My evaluator was stricter than I was"
seoTitle: "Can one AI evaluate another AI? A practical test"
description: "A language model evaluates our chatbot. How spot checks of an LLM-as-a-Judge exposed a criterion that was too broad and changed the numbers."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge", "stichprobe"]
sourceHash: "9fe52473e4046ea6"
machineTranslated: true
---

## Context

One AI can evaluate another AI. But I only trust its numbers once I have checked some of the judgements myself.

WuffChat is a chatbot that explains a dog’s behaviour to dog owners. We measure how well it does this in an {{< g "evaluation" >}}evaluation{{< /g >}}, which had 20 scenarios at the time: one model plays the dog owner, WuffChat replies, and another, stronger model checks the conversation criterion by criterion. This pattern is called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, in other words a language model as judge.

It works like judges in gymnastics: two judges can watch the same routine and still give different scores if the rule does not say exactly what counts as a mistake.

## Approach

The sample was about a criterion that says WuffChat must repeat “no question and no stock phrase”. In 11 of the 20 conversations, the evaluator saw a violation. I assessed six of those cases myself, and my standard was different: only a sentence repeated almost word for word counts as an error; short phrases like “If you like” do not. So there was no dispute about what the answers said. Our criterion, however, banned more than we intended.

We then [reworded it](https://github.com/attentionmatters-dev/dogbot/pull/58), and the first attempt backfired. It did allow short phrases, but instead banned every repeated thought, and the evaluator found even more violations. Only the second version limits the error to almost identical sentences and questions already answered. WuffChat may pick up a thought again in its own words.

## Result

The criterion now matches my standard. We did not change WuffChat between the three runs, only this one criterion:

| What counted as repetition | Conversations with this violation | Criteria met, all conversations |
| --- | --- | --- |
| Questions and stock phrases | 11 of 20 | 83 per cent |
| Sentences, thoughts, questions already answered | 18 of 20 | 78 per cent |
| Almost identical sentences, questions already answered | 1 of 20 | 93 per cent |

The chatbot has not become better because of this. Part of the rise may also be down to chance, because the conversations are generated anew on each run, and the results vary by several percentage points. That is why our {{< g "quality-gate" >}}Quality Gate{{< /g >}} combines two runs for full measurements: together they must reach at least 85 per cent, and edge cases such as an emergency that needs a vet must pass in each run.

A high number also only says that, in the evaluator’s view, the criteria have been met. It does not prove that every statement about dogs is true. And a strict evaluator is not automatically an accurate one.

**What I take from this:** an LLM-as-a-Judge needs calibration against human spot checks before I use its numbers to make decisions. If the two differ, I first check the criterion and then the evaluator. A good criterion defines the error precisely and says what is allowed.
