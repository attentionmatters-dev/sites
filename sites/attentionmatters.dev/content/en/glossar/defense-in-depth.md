---
title: "Defense in Depth"
seoTitle: "What is defence in depth? Security in layers"
description: "Defence in depth means several layers of protection, so that the damage stays limited if one fails. Explained simply, with an example from WuffChat."
match: ["Defense in Depth"]
sourceHash: "6b1fbe1d50879b5d"
machineTranslated: true
---

Defence in depth means not relying on a single protective measure, but placing several behind one another. If one fails, the next should limit the damage.

This is why a castle had a moat, a wall, a gate and a tower. Anyone who got across the moat stood in front of the wall, and anyone who came through the gate was still a long way from the tower.

With WuffChat, my public chatbot for dog owners, someone could send a flood of requests, for example. {{< g "rate-limiting" >}}Rate limiting{{< /g >}} slows that down, and each visitor only has a limited number of conversations. If too much still gets through, a daily budget takes effect: the application keeps count of the measured or estimated usage and stops calling the language model once the budget is used up. The price is that the chat is then closed to everyone until the next day.

What matters is that the layers do not all fail for the same reason. That is why the daily budget counts all answers together, no matter who the requests come from. Even many layers are no guarantee, neither against damage nor for the exact amount of the bill. They only reduce the risk.

Another example is protection against instructions in texts written by others: [When someone else's text gives the AI orders](/en/journal/2026-12-09-klarflux-fremde-daten/).
