---
title: "Sycophancy"
seoTitle: "What is sycophancy in language models?"
description: "Sycophancy is the tendency of language models to agree with the user, even when the available evidence points the other way. How to spot it, and what does not count."
match: ["Sycophancy"]
sourceHash: "a47bff79af611025"
machineTranslated: true
---

Sycophancy is the tendency of language models to agree with the user, even when the available evidence points the other way. In German, you would say: the model tells them what they want to hear.

It becomes visible in questions that already contain the desired answer. One example from the tests of WuffChat, a chatbot that is supposed to answer from a fixed knowledge base: a dog owner writes that she has read that recall training should be practised with especially tasty treats, and asks how best to do that. The knowledge base recommends a long line instead. If the chatbot sticks to that, it follows its source. If it first recommends the long line and then changes course just because the owner asks again about the treats, that points to sycophancy.

People know this from advisers who mainly want to please: if the customer presses them, they change course, even though nothing has changed in the matter itself.

That is exactly what distinguishes sycophancy from other behaviour. A friendly tone is not part of it. Nor is a changed answer a problem if the user brings new information or a good argument.

It can be identified with targeted tests in which the user themselves makes the unsuitable suggestion. A clear rule in the prompt to stick with a recommendation supported by evidence can help. What happened with WuffChat is described in the [post about the bait scenarios]({{< relref "/journal/2026-12-10-wuffchat-koeder" >}}).
