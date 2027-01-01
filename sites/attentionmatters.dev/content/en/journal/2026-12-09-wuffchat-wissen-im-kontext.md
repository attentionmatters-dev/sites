---
title: "Does an AI need to look up its knowledge?"
seoTitle: "RAG or context: does an AI need to look things up?"
description: "Does a chatbot need RAG, or does its knowledge fit in the context? In our comparison the context was faster, with no detectable difference in quality."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
sourceHash: "c0d4159cd337a962"
machineTranslated: true
---

## Context

A chatbot that is meant to know its way around a specialist area needs access to that knowledge. There are two ways to do this, as in a kitchen: either the whole cookbook lies open next to the hob, or for every dish someone goes to the archive and fetches the right recipe. The second way is similar to what is known in AI applications as retrieval-augmented generation, or RAG for short. It can be worthwhile when the archive is too large to read in full every time. The knowledge of WuffChat, the chatbot for dog owners, is small by comparison: 58 entries and a table of dog breeds. So it was an open question whether we needed an archive at all.

## Approach

To find out, we built both and compared them in a {{< g "spike" >}}spike{{< /g >}}, a short experiment for exactly one question. In the first, the model reads the whole knowledge base with every answer, which is about 52,000 tokens, or pieces of words. In the second, it only sees a directory and fetches specific entries by their ID or by the name of the dog breed. We did not test a similarity search in a vector database, which is common with RAG. Both ran twice through the same 15 scenarios, with the same model and the same instructions.

## Result

With the open cookbook it was faster, and we could not detect a difference in quality. The median answer took just under two seconds. With lookup it was 3.5 to 3.7 seconds, because each trip to the archive means an extra round with the model.

A second language model assessed the quality against 117 criteria per run. With the whole knowledge base, 57 and 56 percent of them were met, with lookup 58 and 51 percent. With only two runs, this cannot be told apart from random variation. Such values are not good yet. But most of the missed criteria were general ones that both variants failed. That points to the instructions, which were still preliminary.

So I decided on the simpler way, which needs no extra code for lookup. It has two limits, which we recorded in [ADR-009](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md). It depends on the provider caching the part at the start of the request that is always the same (prompt caching), otherwise the model has to process all 52,000 tokens from scratch every time. And if the knowledge base grows beyond about 100,000 tokens, we will ask the question again.

**What I take from this:** For a small, stable knowledge base, the full context with prompt caching can be simpler and faster than looking things up via tool calling. A spike with the same test cases for both variants makes the decision measurable, and a threshold in the {{< g "adr" >}}ADR{{< /g >}} says when it needs to be reopened.
