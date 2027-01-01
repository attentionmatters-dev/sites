---
title: "My first cluster is up, without an open door"
seoTitle: "A Kubernetes cluster without an open management port"
description: "How do you build a Kubernetes cluster that you can manage without opening it to the outside? With code, a pipeline and a private network."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "oidc"]
sourceHash: "6c3cd001a7e433b5"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. It is also hard to manage. For fruehlux, my cloud platform, I wanted both: a {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster that I can manage from my phone and that still does not expose any management access to the internet.

The server was also meant to be created from code and not by hand. Only accounts and permissions did we prepare once ourselves. Hardly anyone can later rebuild exactly what was made by hand.

## Approach

We separated three ways in: building, managing and visiting. In a theatre, the stage builders, the technicians and the audience do not use the same entrance either.

- **Building:** Text files describe the server, and {{< g "terraform" >}}Terraform{{< /g >}} creates it. When it starts for the first time, it installs k3s, a lightweight variant of Kubernetes. On a pull request, the pipeline shows what would change, [with read access only](https://github.com/attentionmatters-dev/fruehlux/blob/main/.github/workflows/terraform.yml). It may change something only after the merge.
- **Managing:** The server itself opens a connection to a private network that only approved devices belong to. No port is open to the outside for this, so you cannot see this entrance from the street. It is needed mainly for having a look and in an emergency.
- **Visiting:** The entrance for the audience does not exist yet. So far, the firewall only lets ping through from the outside, that is, the simple question of whether the server is there. More will follow only when websites run on the cluster.

The pipeline needs access, too, for example to AWS, where Terraform records what it has already created. There is no permanent key for this. A run that is set up for it receives a short-lived ID card from GitHub through {{< g "oidc" >}}OIDC{{< /g >}}. AWS checks it, and a rule there defines which runs it lets in. Not every provider supports this.

## Result

On 8 December, the cluster ran for the first time. Before that, the pipeline admittedly failed several times. Once, GitHub had changed the format of its ID cards for new repositories, and once a detail for the private network was missing. Mistakes like these during the first setup can hardly be tested in advance, because several providers have to work together. What we learned is now in the {{< g "runbook" >}}runbook{{< /g >}}.

The closed access does have a price. The private network is one more service that can fail. For that case, there is a second way. And it is a single server: if it goes down, the cluster stands still.

**What I take away from this:** With a Kubernetes cluster, it pays to separate provisioning, management and public access from the start. Infrastructure as code with a plan in the pull request and an apply after the merge makes changes traceable, and an overlay network, that is, the private network from above, replaces open management ports.
