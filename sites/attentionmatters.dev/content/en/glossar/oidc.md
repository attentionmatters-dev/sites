---
title: "OpenID Connect (OIDC)"
seoTitle: "What is OIDC in CI pipelines?"
description: "With OIDC, a CI pipeline signs in to a cloud provider without a stored key. What the ID card says and what it does not permit."
match: ["OIDC"]
sourceHash: "f06463dded3d2e07"
machineTranslated: true
---

OpenID Connect, or OIDC for short, is a standard that lets one service confirm to another who is signing in. In a CI pipeline, that is, the automated process that checks and delivers software, a run that is set up for it can use it to identify itself to a cloud provider, without a permanent key being stored for it.

It is like a day pass for a visit to another company. Your own employer issues it, the gate checks it and only opens the doors that were agreed. In the evening it is no longer valid.

Two things happen here that are easily confused:

- **Who are you?** The ID card, a signed token, says for example: I am a run from this repository.
- **What may you do?** The operator sets this beforehand at the cloud provider, usually through a role, and the provider enforces it. It checks the ID card and only then issues temporary access with exactly these permissions. The ID card itself contains no permissions in the cloud.

That is why a short-lived ID card does not help much if the role behind it allows too much. Just as important is the condition that decides which run gets it at all, for example only one from a particular repository and branch. This requires a provider that supports OIDC. Otherwise another way is needed, ideally also with short-lived credentials and always with as few permissions as possible.

The post [An ID instead of a key](/en/journal/2026-11-25-klarflux-anmelden-ohne-schluessel/) shows an example of both steps.
