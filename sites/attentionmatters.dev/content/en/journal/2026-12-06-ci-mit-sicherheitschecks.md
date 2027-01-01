---
title: "Even the watchdog needs a watchdog"
seoTitle: "Supply chain security: protecting the tools in your CI"
description: "A security scanner can itself become the way in. How fixed versions and checksums protect the tools that check a piece of software."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "99ccf694b29d72a2"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. In fruehlux, my cloud platform, no change should be accepted before checking tools have looked at it. These tools run in the CI, that is, in the automatic checks on GitHub, and read all of the code there.

In March 2026, the official extension that many projects use to include the scanner Trivy in GitHub was hijacked. Anyone who included it through one of the manipulated version tags let foreign code run in their own checks. The watchdog itself had then let the burglar in.

## Approach

We use Trivy all the same. It searches the repository for passwords and for known vulnerabilities. Then there is Checkov, which checks the code for the infrastructure against security rules. But we do without the extension and download the program ourselves. Three rules apply:

- **Fixed version:** Exactly the version we have entered runs, and not automatically the latest one.
- **Checksum:** For {{< g "terraform" >}}Terraform{{< /g >}} and Trivy, [a script](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/install_tools.sh) compares the digital fingerprint of the file after the download. If the fingerprint differs, the installation stops.
- **No silent skipping:** If a tool is missing in the CI, the check fails. Without this rule, a run without a scanner would look just as green as one without findings.

Not every Checkov rule suits a small platform. In the first run, Checkov checked the code for our cloud storage and its access rights. Of 27 rules, 21 were met, and I deliberately exempted six. One of them demands a second copy in another region, although older versions already protect against loss. Every exception is explained right next to the place in the code.

## Result

We tested whether the check raises the alarm with an AWS key that we had put there on purpose. Trivy found it, and the check failed.

That does not prove that the tools are safe. The checksum only shows that we get exactly the file we have entered. If it had already been altered at the manufacturer’s end, the checksum does not help. And fixed versions become outdated if nobody takes care of updates.

The check can also turn red although nothing in the code has changed. Then a vulnerability in a dependency has become known since the last run, and that is exactly what it is supposed to report.

**What I take away from this:** Supply chain security also applies to the security tools in the CI: fixed versions (version pinning), verified checksums and a hard stop if a tool is missing. Exceptions to automatically checked rules (policy as code) belong next to the resource, with a reason, so that an exception does not become a habit.
