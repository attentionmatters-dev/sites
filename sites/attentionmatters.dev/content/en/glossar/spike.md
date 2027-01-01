---
title: "Spike"
seoTitle: "What is a spike in software development?"
description: "A spike is a short, time-boxed experiment that settles an open question before a team decides what to build. With an example from WuffChat."
match: ["Spike"]
sourceHash: "3fa9111fcc03f279"
machineTranslated: true
---

A spike is a short experiment with a fixed time box. It settles a question that is open before a team decides what to build, for example whether an approach is fast enough. The result is an insight, not a finished product. The code may be thrown away afterwards.

Before a house is built, a surveyor drills test holes into the ground. That is not a foundation yet, but afterwards it is easier to decide which one is needed.

At WuffChat, a chatbot for dog owners, the question was how the model gets to its knowledge: does it receive everything at once, or does it look up single entries? We tried both with the same test conversations and then decided. How that turned out is described in the [post on the comparison](/en/journal/2026-12-09-wuffchat-wissen-im-kontext/).

A spike needs a question, a time box and a written result, even if the answer is "not like this". If an architecture decision follows from it, I record it in an {{< g "adr" >}}ADR{{< /g >}}.

What the prototype in a spike can do says little about whether it holds up in real operation. Error handling, security and load are usually not checked in it. Anyone who wants to adopt it has to catch up on that first.
