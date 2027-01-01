---
title: "The cluster gets a public door"
seoTitle: "Exposing Kubernetes: ingress, TLS and a fixed IP"
description: "Fixed address, entrance, certificates: how a cluster safely becomes public, and why a harmless Terraform plan almost stopped the server."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "terraform"]
sourceHash: "c1b60bb31312f96b"
machineTranslated: true
---

## Context

Until 10 December, visitors could not reach the cluster of fruehlux, my cloud platform. Now several websites with their own domains were to run on it. But at our hosting provider, the address was tied to the server, and I rebuild that now and then. With every rebuild, the address would have changed, as if a house got a new number after every conversion.

## Approach

A permanent house number also needs a door. We needed three things:

- **A fixed address:** It no longer belongs to the server but is managed separately. A new server takes it over, and it is protected against accidental deletion.
- **An entrance (ingress):** Traefik receives the requests of web visitors and passes them on depending on the domain. It is [already included](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_traefik_values.py) in our {{< g "kubernetes" >}}Kubernetes{{< /g >}} variant, and ingress-nginx, long the usual choice, is no longer maintained. Anyone who arrives without encryption is redirected to HTTPS.
- **Certificates for HTTPS (TLS):** cert-manager fetches them automatically from Let’s Encrypt. Every new domain starts with a test certificate, so that a mistake does not use up the limited number of real ones.

Managing the cluster does not go through this door.

It became tricky when the running server was to get its fixed address. {{< g "terraform" >}}Terraform{{< /g >}} shows a plan in our process before a change is accepted, and this one looked harmless: a small adjustment to the server, no rebuild. Only the code of the provider, that is, the component Terraform uses to control our hosting provider, showed what would have happened. It would have switched the server off, taken its address away and tried to delete it. There was protection against the deletion, but not against the switching off.

The change was not even necessary, because the server already had the addresses. So we told Terraform to skip this field. For this pull request, we also agreed: if the plan still shows any change to the server, it is not accepted.

## Result

The cluster now has a door whose address survives a rebuild. That same evening, attentionmatters.dev could be reached through it, and shortly afterwards we switched to real certificates. Another website now mainly needs a folder in the repository and an entry for the domain.

In return, the platform is now visible to everyone on the internet, including attackers. And everything still depends on a single server. While a rebuild is under way, nobody answers at the address.

**What I take away from this:** For ingress and TLS on a small Kubernetes cluster, Traefik and cert-manager are enough. A Terraform plan shows what changes, but not always how the provider does it. For resources that must not go down, a look at the provider code and a clear merge rule are therefore part of the job.
