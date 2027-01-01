---
title: "GitOps"
seoTitle: "What is GitOps? A simple explanation"
description: "With GitOps, Git says what a system should look like, and a tool keeps restoring that state. What you gain and what is not included."
match: ["GitOps"]
sourceHash: "97380417aa13c422"
machineTranslated: true
---

GitOps is a way of working in which Git says what a system should look like. A tool continuously compares this desired state with the actual one and evens out the differences.

It works like a thermostat. You set the temperature you want, and the heating adjusts, even if someone opens the window in between.

That is the difference from a delivery that is merely triggered by a change in Git. There, a pipeline puts the new version on the server once and does not look again. With GitOps, the comparison goes on, so a later change made by hand is also noticed and corrected, as long as it affects something that is described in Git.

The biggest advantage is that you can trace what happened: every change to the desired state has an entry with time and author, and ideally a reason. It can be checked beforehand and undone afterwards. What someone changes directly in the running system is not recorded there. But only what is described in Git is undone. The stored data of an application is not part of that and needs a backup of its own.

The post [WuffChat runs on my cluster](/en/journal/2026-12-09-dogbot-laeuft/) follows a version on its way through GitOps.
