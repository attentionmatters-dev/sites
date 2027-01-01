---
title: "Quality Gate"
seoTitle: "What is a quality gate? A simple explanation"
description: "A quality gate only lets a change through if it passes defined checks. What a failure holds back, and why every percentage needs an “of what”."
match: ["Quality Gate", "Quality Gates"]
sourceHash: "6a8c8e08ec8ce63a"
machineTranslated: true
---

A quality gate is an automatic check in the CI pipeline that a change has to pass before it is adopted. If it fails, the change stays out and the current version keeps running unchanged. It checks what can be measured: tests green, no known serious security problem, {{< g "evaluation" >}}evaluation{{< /g >}} above the target.

At the airport, this is the security check. Nobody negotiates there about whether the bottle of water can come along this time. The rule is set in advance, and it is the same for everyone.

Some gates technically block a change, others report a failure that a human then decides on.

Every threshold in percent needs to say what it is a percentage of. Two examples from WuffChat:

- **80 percent test coverage** means: of 100 changed lines of code, at least 80 have to be executed by a test. The value says nothing about older code.
- **85 percent answer quality** means: of 100 criteria checked in the {{< g "testset" >}}test set{{< /g >}}, at least 85 have to be met. Some edge cases also have to pass without exception, because a good average could otherwise hide them.

Which threshold is right depends on the project and the possible damage; there is no universal value.

A quality gate does not get tired and makes no exceptions under time pressure. This matters especially when agents write code and nobody reads every line. But it only finds what it looks for. That is why I explicitly treat a quality goal without an automatic check as open.

What to do when a gate turns red for no reason is shown in the post [Weigh three times instead of once]({{< relref "/journal/2026-12-09-klarflux-quality-gate" >}}).
