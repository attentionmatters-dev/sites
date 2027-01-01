---
title: "Runbook"
seoTitle: "What is a runbook? Definition and structure"
description: "When an alert comes in, a runbook says step by step what to do: signs, check, action, and a look at whether it helped."
match: ["Runbook", "Runbooks"]
sourceHash: "db182d705bdc3df1"
machineTranslated: true
---

A runbook is a set of instructions for a specific alert or a specific task in operations. It is written for the moment when someone has to act under pressure and has no time to get into the subject first.

On an aircraft, the emergency checklist is at hand for this. When something goes wrong, nobody improvises, they work through what was written and practised calmly beforehand.

A good entry leads through four steps:

- **Signs:** What can you see? For example: a website does not answer.
- **Check:** What is the reason? If the other sites still answer, probably only this one application is affected.
- **Action:** What helps? If the application was changed shortly before, that is a clue, but not yet a reason to undo the change. Only when the check confirms it and the way back is suitable is the change reversed.
- **Follow-up:** Did it help? What counts is that the site answers correctly again when you call it up, and not just that the alert is gone. If not, the runbook says what to do next or whom to call in.

Any change to the system can make a runbook outdated. The best way to find out whether it is still right is an announced exercise in which someone triggers a fault in a controlled way and fixes it by following the runbook. And it only covers what someone has thought of.

Which criteria belong to stable operation besides runbooks is described in the post [When is a platform stable?](/en/journal/2026-12-12-wann-ist-eine-plattform-stabil/)
