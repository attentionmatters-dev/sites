---
title: "How do you find the weak spots in your own system?"
seoTitle: "Find security risks before something happens"
description: "Where does data flow, and where does it cross a boundary? How a threat model leads from this question to a risk and a measure, shown with an example."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "llm", "open-source"]
sourceHash: "afd267c2ced0dc1a"
machineTranslated: true
---

## Context

My three projects, the platform fruehlux, the chatbot WuffChat and the job search klarflux, already had security measures, but they were scattered: a table here, a decision there, a rule in the pipeline somewhere else. That made it hard to say whether anything was missing.

The police offer burglary prevention advice for homes. Someone walks around the house once and asks at every door and every window: how would you get in here, and what keeps you from doing so? For software, such a tour is called {{< g "threat-modeling" >}}threat modelling{{< /g >}}, and what comes out of it is a threat model.

## Approach

Instead of looking for weak spots, we first draw which data flows where. The interesting places are those where it crosses a trust boundary, that is, leaves an area we control or comes in from outside. Those are the doors and windows.

At each of these boundaries we go through the same six questions. They come from STRIDE, a widely used method: Can someone pretend to be someone else? Change data? Deny something? Read something that is not meant for them? Bring the service down? Gain rights?

An example from WuffChat:

- **Data flow and boundary:** The language model’s answer travels from our server to the visitor’s browser. There it leaves the area we control.
- **Threat and risk:** If the answer contains program code, the browser could run it. We rated the risk as low, but the spot is secured all the same.
- **Measure:** The page shows answers [only as plain text](https://github.com/attentionmatters-dev/dogbot/blob/main/app/dogbot/static/app.js). In addition, a {{< g "content-security-policy" >}}content security policy{{< /g >}} allows the browser to load content only from our own address.

Every measure that has been put in place comes with evidence, for example the place in the code. Some risks I accept deliberately, and that decision is written down there too.

## Result

All three projects now have a threat model in the same format. Such a model is never complete, because it only contains what someone has thought of. That is why the template for every code change asks whether the threat model changes too, for example because of a new service.

We made a mistake along the way: in a public issue, that is, a task entry anyone can read, details of an open vulnerability were briefly visible. It is as if the note about the open cellar window were pinned to the front door. Since then, all three projects follow the rule that [open vulnerabilities are tracked privately only](https://github.com/attentionmatters-dev/fruehlux/blob/main/SECURITY.md).

**What I take away from this:** Threat modelling starts with a data flow diagram and the trust boundaries in it. With STRIDE, each boundary yields concrete threats, and each of them needs a decision, for example to mitigate or to accept it, along with evidence. If you develop in public, you also need a fixed path for open vulnerabilities: track them privately, fix them first, then write about them.
