---
title: "Rate Limiting"
seoTitle: "What is rate limiting? A simple explanation"
description: "Rate limiting bounds how many requests are allowed in a period of time. What happens at the limit, and why it alone does not cap the cost of an AI."
match: ["Rate Limiting"]
sourceHash: "c5c32838d5cbb276"
machineTranslated: true
---

Rate limiting bounds how many requests someone may make in a certain period of time, for example a hundred per hour. Requests are counted by user account, session or internet address, for instance.

An outdoor pool does this with the turnstile: it lets people in only at a steady pace, and anyone who pushes in too quickly is turned away and has to try again later.

When the limit is reached, the service rejects further requests until some are allowed again. On the web there is the status code 429 ("Too Many Requests") for this, and the answer can say with `Retry-After` when a new attempt is worthwhile. People also need an understandable note, otherwise the limit looks like an error.

At WuffChat, a chatbot for dog owners, there is a limit per internet address, so that a single sender cannot trigger any number of answers from the language model.

That alone does not cap the total cost. Many senders each stay below the limit and still use a lot together. That is why WuffChat also has a budget over all requests. How the two work together is described in the [post on opening the chat](/en/journal/2026-12-11-wuffchat-probegespraeche/).
