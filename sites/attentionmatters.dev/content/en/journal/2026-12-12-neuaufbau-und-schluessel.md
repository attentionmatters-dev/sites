---
title: "Eight seconds too early"
seoTitle: "Post-mortem example: learning from an outage"
description: "After an outage, the error is quickly fixed. A post-mortem asks why the process allowed it. An example from the rebuild of a server."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops"]
sourceHash: "363726c2c0bc8421"
machineTranslated: true
---

On 11 December, I rebuilt the server of fruehlux, my cloud platform, as planned. Once the new server was ready, all websites and WuffChat were still not properly reachable for around 30 minutes. No data was lost, but the outage showed a weakness in our process.

## Context

In fruehlux, passwords and other secrets are stored encrypted in Git, with {{< g "sops" >}}SOPS{{< /g >}}, and the server decrypts them. Until now, every new server created a key pair of its own for this. After every rebuild, I had to enter the public part in GitHub by hand and then start a run that encrypts everything again.

It is as if a recipient kept moving house, and someone had to give the sender the new address every time. If it arrives too late, the post still goes to the old one. That is what happened this time. The run started eight seconds after I had reported the new value as entered, and it still encrypted for the old server. Presumably the value had not been saved yet, but that cannot be proven. The new server could not decrypt one single secret, and that held up all applications, even those that do not need any.

## Approach

The error was quickly fixed, a second run with the right value was enough. But that would only have dealt with this one outage. So in the {{< g "post-mortem" >}}post-mortem{{< /g >}} ([available here](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/postmortems/2026-12-11-sops-key-mismatch.md)), we asked why the process had allowed the error, and not who had made it.

Two answers were decisive: a person had to copy a value, and nothing checked whether it matched the running server. This led to three changes:

- **The manual step goes away.** The platform gets a fixed key that the pipeline installs itself after every rebuild.
- **A wrong key is noticed earlier.** A new check [no longer lets through any file that is encrypted for a different key](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_sops_recipients.py).
- **The rebuild only reports success once the applications are ready again.** Until now, a person noticed that in the browser.

## Result

The changes are built, but so far only the check of the files is in effect. The other two take hold as soon as the fixed key is in place. Whether they work, I will only know when another rebuild goes through without a value copied by hand. Until then, the problem is not solved, only worked on. What is also still missing is an alert that speaks up when a delivery fails.

**What I take away from this:** A blameless post-mortem, that is, a review that does not look for someone to blame, separates the trigger from the cause in the process. The cause leads to measures, and each of them needs evidence, which for a failed rebuild means a successful one. Manual steps in handling secrets are an operational risk, even when they are well documented.
