---
title: "A house rule for AI sessions"
seoTitle: "Fixed rules for AI sessions: CLAUDE.md and CI"
description: "A new AI session does not know what was agreed in the last one. How working rules get into the repository and which part an automated check takes over."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
sourceHash: "2278faf095ec51e8"
machineTranslated: true
---

## Context

The next session does not know what only stands in the chat. In fruehlux, my cloud platform, we work in such a way that Claude implements and I decide. Until now we had made many of the agreements for this only in conversation.

It is like a block of flats where the rules are only passed on by word of mouth. Every new tenant hears them differently or not at all, until someone puts up house rules in the stairwell.

## Approach

Our house rules consist of two files in the repository, right where the code is:

- **[CLAUDE.md](https://github.com/attentionmatters-dev/fruehlux/blob/main/CLAUDE.md)** is written for the AI, and Claude Code reads it at the start of a session. It contains hard rules, such as no credentials in the repository, and the way we work together: only ever one question at a time, and honest assessments without flattery.
- **[CONTRIBUTING.md](https://github.com/attentionmatters-dev/fruehlux/blob/main/CONTRIBUTING.md)** describes the path from an idea to a finished change, for people and AI alike. It also says when a task is clear enough to start (Definition of Ready) and when it is finished (Definition of Done).

Because both files are in Git, you can look up when a rule was added, and a change to them takes the same path as a change to the code.

Reading a rule does not yet mean following it. So a script checks some of the rules, and it is the same script on your own computer and in CI, that is, in the automated check of every change on GitHub.

Much of this comes from klarflux, my second project, where this way of working was already further along. So that the copies do not drift apart unnoticed, fruehlux keeps a list of the shared building blocks with their origin and deviations.

## Result

Every new session now starts with the same rules. That does not yet tell it the state of the work. This has to be written down too, in the task or the roadmap, otherwise the explaining starts all over again.

One gap showed right at the start. Locally the check is meant to start by itself before every commit, and in my cloud sessions from the smartphone that usually did not happen. That makes it all the more important that the check in CI is binding.

**What I take away from this:** Working rules for AI agents belong in the repository under version control (docs as code) and not in the chat, and every handover includes the current state in writing. A rule that can be checked automatically becomes a check in CI, because an instruction alone can be overlooked.
