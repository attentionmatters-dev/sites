---
title: "Flux"
seoTitle: "What is Flux? GitOps for Kubernetes explained"
description: "Flux keeps a Kubernetes cluster in line with the files in Git. What it takes care of, how it differs from GitOps and where it stops."
match: ["Flux"]
sourceHash: "927f244843e54f08"
machineTranslated: true
---

Flux is a tool that runs inside a {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster and continuously compares it with files in Git. It reads there what should be running, compares it with what is running and evens out the differences in everything it manages. With {{< g "sops" >}}SOPS{{< /g >}}, it can decrypt encrypted secrets when it delivers them.

It works like a caretaker with a building plan. The caretaker regularly walks through the house and puts everything where the plan says it belongs. Anyone who wants to change something does not talk to the caretaker, but changes the plan.

{{< g "gitops" >}}GitOps{{< /g >}} is the name of the way of working in which Git defines the desired state. Flux is one of the tools that put it into practice, another is Argo CD.

Flux does not check whether the plan makes sense. It tries to carry out whatever is in the part of the repository it watches, so changes have to be checked beforehand. It also only looks after what is in the plan. The files are grouped into packages called Kustomizations. If, for example, a secret in one of them cannot be decrypted, Flux delivers nothing new from that package. What is already running usually keeps running, and without an alert nobody notices at first. On a newly built server, however, nothing is running yet, so in our case all applications were down: [Eight seconds too early](/en/journal/2026-12-12-neuaufbau-und-schluessel/).
