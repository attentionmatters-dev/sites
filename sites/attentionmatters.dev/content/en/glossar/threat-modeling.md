---
title: "Threat Modeling"
seoTitle: "What is threat modelling? Explained simply"
description: "Threat modelling looks for security risks before something happens: where does data cross a boundary, what can go wrong there and what helps against it?"
match: ["Threat Modeling", "Bedrohungsmodell", "Bedrohungsmodelle", "Bedrohungsmodellen"]
sourceHash: "319a24e4d73e4ca3"
machineTranslated: true
---

Threat modelling is the planned search for security risks in a system, ideally before something happens. It follows four questions: what are we working on, what can go wrong, what are we doing about it, and was that good enough?

The police offer something similar for homes, burglary prevention advice. Someone walks around the house once and asks at every door and every window how you would get in and what can be done about it.

In software, the doors and windows are the trust boundaries, that is, the places where data moves between areas that are trusted to different degrees. One example is the boundary between the internet and a public chatbot:

- **Threat:** Someone sends a flood of requests.
- **Consequence:** Every answer costs money, and in the worst case the chat is no longer available to others.
- **Measure:** Limits per visitor slow the requests down. Once a daily budget is used up, the application stops calling the language model. The chat is then closed for that day, and the provider’s bill can differ from the usage counted. This remaining risk is known.

There are catalogues of questions so that nothing obvious is forgotten at any boundary. A widely used one is STRIDE with six kinds of threats: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege, so for example a forged identity or altered data.

The result is called a threat model. It is never complete, and it goes out of date when a new connection is added and nobody adjusts it. How we work with it is described in the post [How do you find the weak spots in your own system?](/en/journal/2026-12-20-bedrohungsmodelle/)
