---
title: "From five websites to one"
seoTitle: "One shared website or several separate ones?"
description: "When is one shared website better than several separate ones? Using five sites of our own: what spoke for merging them, and the drawback it has."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "d93cfcd6d8ca6402"
machineTranslated: true
---

## Context

Whether several websites belong together comes down to two questions: what do they share, and how do visitors move between them? For my umbrella brand Attention Matters and its four projects, five separate sites were planned at first, each with its own domain and its own repository, that is, its own store for texts and code.

## Approach

The first question led to a shared repository. All sites were meant to have the same design and to change rarely. Five repositories would have meant maintaining design, build process and delivery several times over. So three sites first came from one repository and in one package, and the other two followed shortly after.

A day later the five sites stood at five addresses, and that raised the second question. For visitors it was like a house in which every room can only be reached via the street: anyone going from the start page to a project landed on another domain with another menu and had to go back for the journal. The shared technology behind it did not help the visitor. With [ADR-0024](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0024-project-pages-under-attentionmatters-dev.md) I therefore made the projects subpages of attentionmatters.dev, with one menu and one journal. The project domains redirect there.

The WuffChat chat, on the other hand, stayed separate. It is meant to be used like an app on a smartphone, and there everything gets in the way that is not part of the conversation.

The English version was added on the same day. The translation only had to be built into one repository.

## Result

There is now one website in two languages. A new page is essentially one more file, and delivery through {{< g "gitops" >}}GitOps{{< /g >}} is the same for all of them.

The drawback: an error in the build holds up all pages, and a faulty version affects all of them at once. The way back is to enter the previous version in Git again.

For other cases the answer can be different. If the sites have different teams, a design of their own or their own schedules, the advantages of separation may outweigh the rest. And a project that becomes a product of its own can use its domain itself again.

**What I take away from this:** A shared repository suits sites that share design and delivery. Whether it should also be one shared website is a separate question of information architecture, and it is answered by the visitor’s path and not by the technology.
