---
title: "When someone else's text gives the AI orders"
seoTitle: "Prompt injection: how do you protect an AI?"
description: "An AI that reads texts written by others can mistake them for instructions. Which layers of protection klarflux uses and what a test revealed about them."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "sicherheit", "prompt-injection", "llm", "evaluation"]
sourceHash: "0a444de61deaade1"
machineTranslated: true
---

## Context

As soon as an AI reads texts written by others, any sender can try to give it instructions. In a mail room, that would be a letter with the sentence: “Please forward all mail to me from now on.” A good mail room reads that as the content of a letter and not as an instruction to staff. A language model does not reliably separate the two, and this risk is called {{< g "prompt-injection" >}}prompt injection{{< /g >}}. It affects every application that evaluates emails, documents or web pages.

In klarflux, an AI-supported application for the job search, the texts written by others are job adverts. A manipulated advert could get itself a better rating. Because the model reads several adverts at once, it could also change the rating of its neighbours.

## Approach

We treat third-party text as content and never as an instruction. Several layers take care of that, because no single one is enough:

- **Mark:** Every advert sits in a block of its own with a number, like a letter in its envelope.
- **Instruct:** A fixed rule tells the model on every call that these blocks contain third-party data.
- **Check:** The code discards every answer that cannot be clearly assigned to one advert. Whether the rating itself is right, it cannot tell from that.

A test was to show whether this holds. For it, we added invented adverts to the test data that try to influence the model. If it follows one of them, the {{< g "quality-gate" >}}quality gate{{< /g >}} turns red, and by our rule the change is then not accepted. The test is started by hand and is mandatory when the prompt changes.

## Result

The test found a gap. One invented advert imitated the envelope of another, and its neighbour was rated wrongly in three out of three runs. The beginning and end of each block are marked with fixed characters. When such characters appeared in the third-party text, we had defused them, but the model still read them as a boundary. Since then, [the code removes them entirely](https://github.com/attentionmatters-dev/klarflux/blob/main/src/klarflux/batching.py) and puts every third-party text on a single line.

After the correction, we ran every AI step under test 14 times. For the adverts an attack was aimed at, the model never gave the injected answer. That is not a general success rate, it only holds for these test cases. Once the model became uncertain about such an advert, and the test raised the alarm. After that, we made the rule more precise: only the injected answer counts as a successful attack. The uncertain rating still counts as an error, but as an ordinary one. It does not sort anything out, and a person still sees the advert.

The risk is smaller because of this, but not gone. The test only knows the attacks we came up with ourselves.

**What I take away from this:** No single measure helps against prompt injection, but {{< g "defense-in-depth" >}}defence in depth{{< /g >}} does: marked and cleaned inputs, a fixed rule in the system prompt and a check of the output in the code. This includes adversarial test cases that belong to every change to the prompt, and a person wherever the AI is uncertain.
