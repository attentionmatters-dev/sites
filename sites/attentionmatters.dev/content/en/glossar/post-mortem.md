---
title: "Post-Mortem"
seoTitle: "What is a post-mortem? Learning from incidents"
description: "A post-mortem works through an incident: timeline, causes and measures, without asking who is to blame. What belongs in it and when it has an effect."
match: ["Post-Mortem", "Postmortem"]
sourceHash: "b32d2b7f2b41aa87"
machineTranslated: true
---

A post-mortem is the written review of an incident, for example an outage. It clarifies what happened, why it could happen and what changes as a result. If it deliberately does not ask who is to blame, it is called a blameless post-mortem.

Aviation has worked this way for a long time. After an incident, people do not first ask who is to blame, but which display, which checklist or which arrangement failed. People who do not have to fear blame are more likely to report mistakes, including small ones.

Four parts belong together:

- **Timeline:** What happened when, and how was it noticed?
- **Impact:** Who or what was affected, and for how long?
- **Causes:** What triggered the error, and why did the process not prevent it? Usually, several things come together.
- **Measures:** What will be changed so that it is unlikely to happen again, and how can you tell that it works? For example, the pipeline takes over a value that someone previously had to copy.

Often, not everything can be established for certain. Then that belongs in it, too, and an assumption is marked as an assumption. And a post-mortem that leads to no measure, or whose measures are left undone, is only a report.

The post [Eight seconds too early](/en/journal/2026-12-12-neuaufbau-und-schluessel/) shows how an outage led to concrete changes.
