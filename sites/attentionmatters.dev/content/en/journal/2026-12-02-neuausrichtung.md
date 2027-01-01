---
title: "First the hut, then the summit"
seoTitle: "How to scope an MVP so that a big project can be finished"
description: "How do you cut a big project so that it can be finished? With a few testable criteria for the MVP and a list of everything that has to wait."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "8e0d708b83106f8d"
machineTranslated: true
---

## Context

A big vision is motivating, but it does not say when you are done. With fruehlux, my own cloud platform, I had exactly this problem. In February a foundation was in place, and above it a {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform was planned, with its own AI models and automated checks for regulations and standards such as DORA, NIS2 and ISO 27001. Then the project rested for nine months.

If you go into the mountains, you aim for a hut on the first day and plan the summit from there. That is how I wanted to start fruehlux again.

## Approach

First I narrowed the goal: a platform that runs my own applications. From that we derived a small first result, a minimum viable product (MVP, [ADR-0008](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0008-mvp-scope-and-public-visibility.md)). It counts as done when six points are met, and each of them can be checked. One of them, for example: the server and its network can be created and torn down again from code with one command each. “A good platform” would not be such a point.

Just as important is the list of what is not included. High availability, several clusters and AI models of our own on the platform are not part of the MVP. The regulations become a separate, later project, because covering them credibly takes weeks and cannot be proven without a real audit. It does not work entirely without security, though: simple security checks on every change are part of it from the start.

The scope also shaped the technology. Because the platform is meant to be reachable all the time and one server is enough for that, Kubernetes will run in the lean variant k3s on a single server. If that server fails, the platform cannot be reached. For the MVP I accept that.

## Result

The vision has turned into a hut within reach. None of the six points is fully built on this day, but it is clear how I will recognise that the MVP is done. That should be the case by the end of the year.

Something else came up while tidying. An old decision described a lock that prevents two runs from changing the same infrastructure at the same time. It had never been built, and we are now making up for that ([ADR-0011](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0011-s3-native-state-locking.md)). So before you cut the scope anew, you have to look at what is really there.

**What I take away from this:** An MVP needs a few acceptance criteria that can be answered with yes or no, and next to them an explicit “out of scope” list. What is postponed is named and given a place, for example as a later project of its own. And documented decisions should be checked against what has been built before the new plan rests on them.
