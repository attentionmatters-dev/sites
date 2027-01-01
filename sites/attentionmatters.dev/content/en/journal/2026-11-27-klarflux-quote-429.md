---
title: "The architecture was ready, only the quota was missing"
seoTitle: "No quota for the AI model: what now?"
description: "Without quota for the AI model, every call in klarflux failed with error 429. What to check before the decision, and which way out worked."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "b91aae2623348880"
machineTranslated: true
---

## Context

That an AI model is available from a cloud provider does not yet mean that your own account may use it. In between lies the quota, the amount the provider allots to a project. That is where my first decision for klarflux failed.

klarflux is software for the job search, and a language model was meant to give a rough assessment of new jobs there. I wanted to use Claude Haiku, a model by Anthropic, through Vertex AI, Google's AI platform ([ADR-0021](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0021-ai-model-access.md)). Much spoke for it: the sign-in to Google already worked without a stored key, and processing would have stayed in the EU.

## Approach

Every call came back with `429 RESOURCE_EXHAUSTED`. That sounds like too many requests, but here it meant something else: our new project had no quota at all for models from partners such as Anthropic. I requested one, and Google declined until the project and the billing account have existed for longer.

It was like a new house whose wiring is in place, but which the grid operator has not connected yet. Working on the wiring does not help then.

That left three ways. Waiting would have delayed this step by days, with an open outcome. The Gemini models from Google that we tried were not available to the new project either. So on the same day we switched to Anthropic's own interface ([ADR-0022](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0022-anthropic-api-for-role-fit.md)).

This way out has a price. There is now a key after all that has to be protected, and processing is no longer explicitly fixed to the EU. I weighed that and accepted it for this purpose. In another project, exactly this point can rule the way out.

## Result

Since 27 November klarflux has been able to assess new jobs with Claude Haiku, at first only as a trial and without sorting anything out. The provider is a setting, and the part of the code for Vertex AI stays. If the quota comes later, the route through Google can be looked at again. We rolled back the changes in Google Cloud so that no unused permissions are left there.

Even a granted quota, by the way, is no promise that there is always enough capacity. A successful trial call only shows that access works on that day.

**What I take away from this:** Before an architecture decision for an AI model comes a real call from your own cloud project, along with a look at quota and activation. A provider adapter behind a configuration keeps the way out open. And an {{< g "adr" >}}ADR{{< /g >}} may be superseded on the same day, as long as both decisions can still be read with their reasons.
