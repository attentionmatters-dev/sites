---
title: "A key no one copies any more"
seoTitle: "Automating key management when rebuilding a server"
description: "When a server is rebuilt, nobody should have to copy a key any more. How the pipeline does this with SOPS and AWS KMS, and where a person approves."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "post-mortem"]
sourceHash: "538278069a2605e1"
machineTranslated: true
---

## Context

If a person has to transfer a key after every rebuild, it goes wrong at some point. For fruehlux, my cloud platform, that point came on 11 December: an outdated value slipped through, and after the rebuild none of my sites was properly reachable for about another half an hour.

The key opens the secrets of the applications, which are stored in Git, encrypted with {{< g "sops" >}}SOPS{{< /g >}}. Until now, every new server created its own, and afterwards everything had to be encrypted again. It was as if a hotel had to cut all its room keys again after every renovation and hand them out at reception by hand.

## Approach

The first decision was a fixed key for the whole platform. A check makes sure that [all secrets in Git are encrypted for exactly this key](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_sops_recipients.py). It stays valid longer than one per server and therefore has to be better protected. So the question is where it is kept.

A secret in GitHub would have been the easy way. But I would have had to paste the key in by hand once, and there is no comparable log there of when it is used. So now the key itself is stored encrypted in Git, sealed with AWS KMS, a service for key management. Only the part of the pipeline that changes the platform may open it, and every unsealing is logged at AWS. What happens to the opened key afterwards, this log does not show.

This pipeline installs the key itself after a rebuild. To do so, it signs in to AWS with a short-lived ID card via {{< g "oidc" >}}OIDC{{< /g >}}. That connection already existed.

Not everything should run without me. The basic setup at AWS determines which permissions the pipeline has there. For this, too, I had to copy credentials by hand until now, with the same danger of getting it wrong. The copying normally goes away, but every run waits for my approval. Otherwise the pipeline could extend its own permissions.

## Result

As of today, the sealed key is in Git, and the pipeline installs it. The first run with the sealed key failed all the same. The pipeline now only reports success when all building blocks of the platform are ready, and one login component that no application used any more never had been. This was already known, it had just never stopped a run before. We removed it.

A rebuild now needs two runs to be started and no copied value. The first complete one this way is still to come. A rebuild already depended on AWS before, and now key management joins as another building block.

**What I take away from this:** In secrets management, it pays to separate two things that are easily confused: copying values, which a machine does better, and approving permissions, which stays with a person. This includes a readiness check that only turns green when the applications really are ready.
