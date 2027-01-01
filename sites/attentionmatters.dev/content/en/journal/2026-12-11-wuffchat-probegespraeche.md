---
title: "Open to everyone, with a fence"
seoTitle: "Opening an AI chat to everyone while limiting costs"
description: "A public AI chat without a login costs money with every message. How several limits in a row bound the risk, and what they do not achieve."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "f0f6cf8021b5ec92"
machineTranslated: true
---

## Context

An AI chat without a login carries a particular risk: every message calls a language model and costs money, whether a person is writing or a program. For WuffChat, my chatbot for dog owners, a login was therefore planned at first. But I wanted everyone to be able to try it right away. Before that, it had to be clear what happens in the worst case.

## Approach

An outdoor pool does not rely on a single precaution either. There is a ticket desk, a turnstile and a maximum number of guests, and each catches something different. Following this pattern we put several limits in a row, which in security is called {{< g "defense-in-depth" >}}defense in depth{{< /g >}}:

- **Per visitor** there are only a few trial conversations, and each conversation has a maximum length.
- **Per period of time** {{< g "rate-limiting" >}}rate limiting{{< /g >}} bounds how many messages may come from one address.
- **By origin** the chat rejects requests whose details do not match its own page. That keeps some unwanted traffic away. It does not prove that a person is writing, and it does not prevent all abuse.
- **For everyone together** there is a daily budget. It is based on the usage that the provider of the model reports. Once it is used up, WuffChat does not call the model again until the next day.

As a separate safeguard there is also a spending limit at the provider of the model.

The limits in the list sit in WuffChat itself and not in the platform it runs on, because only the application knows what a message costs.

We also considered a small computing task that the browser has to solve before each conversation. I decided against it, because it means more code and would not have changed the worst case.

## Result

Since 11 December WuffChat has been [available without a login](https://github.com/attentionmatters-dev/fruehlux/blob/main/apps/dogbot/ingress.yaml). Anyone who has used up their trial conversations sees a note on how to write to me.

The limits have side effects that I accept deliberately. People behind the same internet address, in an office for example, share their trial conversations. And when the daily budget is used up, the chat is closed for everyone, including someone who is just arriving for the first time. The budget stops further calls as soon as the recorded usage reaches the limit. That is no guarantee for the invoice, and it limits availability as well. For a free preview that fits, for a service that someone relies on it would not be enough.

**What I take away from this:** Before opening an LLM endpoint, the worst case counts first and not the normal visitor. Rate limiting and an origin check reduce abuse, the budget over all calls bounds the possible damage. What visitors see at the limit belongs in the design as well.
