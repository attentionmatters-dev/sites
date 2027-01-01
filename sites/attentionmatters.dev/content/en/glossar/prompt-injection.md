---
title: "Prompt Injection"
seoTitle: "What is prompt injection? Explained simply"
description: "Prompt injection: a text slips instructions to a language model. Why that works, what helps against it and why no protection is complete."
match: ["Prompt Injection"]
sourceHash: "b7ab5a94fce053c8"
machineTranslated: true
---

Prompt injection is the attempt to slip a language model someone else’s instructions through a text. The text can be in an email, a document or a web page that the model is only supposed to read, or it can be typed directly into a chat.

It resembles a fake notice in the stairwell. It looks like a message from the property management, and anyone who does not check where it came from acts on it.

This is possible because a language model receives task and content as one continuous text. It cannot reliably tell which part of it is an instruction and which is only meant to be read.

So far this cannot be prevented entirely, but it can be limited. Third-party text is marked as such, the model gets a fixed rule about it, and the code checks whether the answer has the expected form. It does not, however, recognise a wrong answer in the right form. It also helps to allow the model very little: a chatbot that can only answer will not send emails, even after an injected instruction.

What these layers look like in practice, and where one of them failed, is described in the post [When someone else's text gives the AI orders](/en/journal/2026-12-09-klarflux-fremde-daten/).
