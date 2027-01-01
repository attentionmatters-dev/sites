---
title: "WuffChat is public"
seoTitle: "When is an AI chat ready for the public?"
description: "When may an AI chat go public? Three prerequisites for the release candidate of WuffChat, and what was still open afterwards."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "e1724dadd458611b"
machineTranslated: true
---

## Context

For an AI chat, public and finished are two different things. WuffChat, my chatbot for dog owners, has been available at [app.wuffchat.de](https://app.wuffchat.de) without a login since 11 December. I call this state a {{< g "release-candidate" >}}release candidate{{< /g >}}, because it is like a dress rehearsal in front of an audience: the play stands, and that is exactly why you notice what does not work yet.

## Approach

Three questions had to be answered before the opening:

- **Are its answers good enough?** There is a {{< g "testset" >}}test set{{< /g >}} with 21 scenarios and 163 criteria for this. At least 85 percent of the criteria should be met ([ADR-005](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md)), and three edge cases, among them an emergency with the dog, should always pass. On 10 December, before the opening, both were fulfilled: 88 percent over two passes, and all three edge cases passed.
- **What can abuse do?** Because every answer costs money, the chat was given [limits of its own](/en/journal/2026-12-11-wuffchat-probegespraeche/) before the login was dropped.
- **Can it be switched off again?** Delivery runs through {{< g "gitops" >}}GitOps{{< /g >}}, so start and stop are a change in the repository.

## Result

Like any dress rehearsal, this one showed what is still missing.

On 11 December, the day of the opening, the test set ran once more, this time with one criterion that we had adapted to new first aid texts. 86.8 percent of the criteria were met, again counted over two passes. This time the {{< g "quality-gate" >}}quality gate{{< /g >}} was not passed all the same: in the emergency, in one of the two passes, WuffChat did not address the human with the informal German "du". The advice itself was right, namely to go to the vet immediately. That sounds like a small thing, but there should be no exception for the edge cases ([result in the pull request](https://github.com/attentionmatters-dev/dogbot/pull/86)). On 12 December, as I write this, the point is still open.

Operations had a gap as well. Shortly before the opening, after a planned rebuild of the server, all sites were not properly reachable for about half an hour, because a secret was still encrypted for the old server. I noticed it in the browser, because there was no alert for it.

WuffChat is public all the same, as a free preview. For a service that others rely on, both points would have to be judged differently. What the test set cannot show either: how people who did not build WuffChat talk to it.

**What I take away from this:** Before the public release candidate there were an {{< g "evaluation" >}}evaluation{{< /g >}} with a threshold set beforehand, limits against abuse and a prepared way to switch it off. What is still missing afterwards should be named openly, here an edge case in the test set and the alerting. Whether that is enough for the opening depends on what a mistake means for the users.
