---
title: "WuffChat runs on my cluster"
seoTitle: "GitOps in practice: from code to cluster"
description: "How does an application get into operation in a traceable way? The path of a version from the code change to the running chatbot and back again."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "1acf20632c4c0191"
machineTranslated: true
---

## Context

On 9 December, WuffChat ran for the first time on fruehlux, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform. That morning, there was no path for it yet, neither on the side of the application nor on the side of the platform.

I did not want to simply upload the application. Later on, it should be possible to say for every version what is running, since when, and how to get back to the previous one.

## Approach

Building and delivering are separate: WuffChat’s repository builds, fruehlux delivers. It is like a manufacturer and a shop. The manufacturer packs the product and puts it in the warehouse, and the shop decides with its order list what goes on sale. A version takes this path:

1. **Building:** Every pull request for WuffChat produces a finished package, a container image, which is briefly started the way it will later run on the platform. After the merge, the image is published with a unique identifier that is never assigned again.
2. **Ordering:** fruehlux is meant to look for new versions regularly, and it [enters them in a file](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/update_image_tag.py) through a pull request, that is, as a proposed change that can be checked. If the checks are green, it is merged automatically.
3. **Comparing:** {{< g "flux" >}}Flux{{< /g >}}, a tool inside the cluster, compares the files with what is running at short intervals and brings about the state they describe. It does not ask first, so the checks have to work before that.

So the manufacturer does not stock the shelves: WuffChat has no write access to the platform. Its access key for the language model is stored in the repository, encrypted with {{< g "sops" >}}SOPS{{< /g >}}, and only the cluster decrypts it.

## Result

At 23:35, I merged the pull request that sets the number of running instances from 0 to 1 in a file. Shortly afterwards, WuffChat was running. It cannot be reached from the outside yet, the public address is still missing.

![The command line shows WuffChat (internally DogBot): 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

Since then, every delivered version is in the Git history. To return to an earlier one, it should be enough to undo the entry (a revert). Flux then restores the earlier image and its configuration, provided the image is still available and the comparison succeeds. That has not been shown yet. WuffChat keeps ongoing conversations only in memory. A restart ends them, and a revert does not bring them back either.

The chain admittedly does not run smoothly yet: the search for new versions is set up, but on 9 December it did not start by itself a single time. We triggered the first version by hand.

**What I take away from this:** With {{< g "gitops" >}}GitOps{{< /g >}}, every deployment becomes a commit, and the way back starts with a revert. It restores the version described, not the ongoing conversations. Separating the build in the application repository from the delivery in the platform repository keeps write permissions small.
