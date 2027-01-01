---
title: "Kubernetes"
seoTitle: "What is Kubernetes? A simple explanation"
description: "Kubernetes runs applications in containers: you describe what should be running, and Kubernetes keeps it running. With an example and limits."
match: ["Kubernetes"]
sourceHash: "657a5f5791412938"
machineTranslated: true
---

Kubernetes is a system that runs applications on one or more servers. For this, the applications are packed into containers, that is, packages with everything they need to run. You describe what should be running, and Kubernetes makes sure it stays that way.

An example: two copies of a website should be running. For each of them, Kubernetes looks for a server with enough free computing power and memory and starts it there. If one crashes, Kubernetes restarts it without anyone stepping in.

It is like the shift manager in a restaurant. The plan says two people should be serving in the evening. If someone drops out, the manager finds a replacement, and the plan stays the same.

That alone does not make an application fail-safe. If there is only one server and it goes down, even Kubernetes has nowhere left to move things. And it can check whether an application answers, but not whether the answer is right.

For small environments, there are lightweight variants such as k3s. The post [My first cluster is up, without an open door](/en/journal/2026-12-09-cluster-aus-code/) describes how I started with it.
