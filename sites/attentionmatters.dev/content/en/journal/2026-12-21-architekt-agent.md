---
title: "Who tidies up after the agents?"
seoTitle: "What CI does not find: an architect agent takes a look"
description: "Automated checks only find what there is a rule for. What an architect agent found on top of that and why a person decides."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
sourceHash: "2a7ff9ffeb991dc1"
machineTranslated: true
---

## Context

In my projects Claude writes most of the code, and CI, a series of automated checks, controls every change. But it only finds what there is a rule for. It does not notice that the code of an experiment is still in the repository after the decision, or that a README describes an outdated state. Taken one by one, this is harmless. When it piles up, it becomes a problem, because the next agent reads it too and may take it to be correct.

## Approach

For such leftovers we have an architect agent. Its model is internal audit in a company: it does not check every single transaction, but looks at the whole from a distance, writes a report and leaves the decision to management.

CI compares every change with fixed rules. The agent is meant to look at the state of the repositories regularly and independently of single changes, and to search for leftovers, contradictions and gaps. That takes judgement, and judgement can be wrong. So I decide on every finding.

## Result

The very first report found real leftovers:

- In fruehlux, my cloud platform, six architecture decisions were still marked as proposals, although they had already been accepted and implemented.
- In WuffChat, my chatbot for dog owners, [the code of a finished experiment was still there](https://github.com/attentionmatters-dev/dogbot/pull/105).
- The README of this website [announced a link to the chat](https://github.com/attentionmatters-dev/sites/pull/62) that already existed.

Another finding shows how the two kinds of check complement each other. The pages of this website are not supposed to load anything from third-party servers, and a script checks this on every change. But there was no test for the script itself. If it had broken, CI would have stayed green. Now [tests deliberately build faulty pages](https://github.com/attentionmatters-dev/sites/pull/66) and establish whether the check rejects them. So a finding by the agent became a fixed test.

After my approval, the agent proposed one correction itself as a pull request. A fixed check rejects changes to rules, workflows, prompts and dependencies in that case, and such a proposal is not merged by itself. What the agent has overlooked, however, its report does not show.

**What I take away from this:** A quality agent does not replace CI, it complements it. What can be put as a clear rule belongs in a deterministic check on every change, and that check needs a test itself. For outdated documentation or dead code, a regular architecture review by an agent is a good fit, one that reports findings and leaves the decision to a person ({{< g "human-in-the-loop" >}}human in the loop{{< /g >}}).
