---
title: "Groundedness"
seoTitle: "What is groundedness in AI answers?"
description: "Groundedness shows whether the statements in an AI answer are supported by a given source. How the check works and what it does not prove."
match: ["Groundedness"]
sourceHash: "2e0114349548dcb5"
machineTranslated: true
---

Groundedness shows how far the statements in an AI answer are supported by a given source. This source can be a document or a knowledge base, that is, a curated collection of texts from which the AI is meant to answer.

One example is WuffChat, a chatbot for dog owners. In its knowledge base, the lead line is given for a dog that does not come when called outside. The chatbot is meant to pass on this selected knowledge and not tips from the internet. That is why every recommendation and every explanation in its answer is compared individually with the knowledge base:

- **Supported:** “Use a lead line.” That is exactly what the source says.
- **General:** “Practise recall with treats.” That is a common tip, but it is not in the source.
- **Contradictory:** “Just let him run free until he comes back on his own.” That goes against the recommendation in the source.

It is a bit like a food inspector asking for proof of origin for every ingredient. If it is missing, the ingredient stands out, even if it looks fresh.

However, the proof only says where a statement comes from, not whether it is true. If the source contains an error, a false answer can still be well supported. Conversely, a general tip can be right even if it is not in the source.

How we checked this with WuffChat is explained in the [post about the bait scenarios]({{< relref "/journal/2026-12-10-wuffchat-koeder" >}}).
