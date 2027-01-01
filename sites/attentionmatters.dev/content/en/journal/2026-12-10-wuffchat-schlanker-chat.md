---
title: "A chat without a framework"
seoTitle: "Chat UI: do you need a framework for it?"
description: "How much technology does a chat UI need? For WuffChat a static page without framework or build was enough. When that fits and when it no longer does."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "971a5f8a5c2820c3"
machineTranslated: true
---

## Context

How much technology a user interface needs depends on what it has to do. The one for WuffChat, a chatbot for dog owners, has little to do: send a message, show an answer and say when something does not work.

There was already an interface from the old version, built with React, a framework, that is, a ready-made construction kit for interfaces. But it was made for a different flow, and it brought a build step and dependencies of its own that someone has to keep current. So I had the choice of rebuilding it or starting small again.

## Approach

I decided on the fresh start, as lean as possible ([ADR-010](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)). It is like packing for a day hike: the big backpack is not wrong, but you carry it all the way, even if only the lunch box is in it.

The decision is for a static page of HTML, CSS and plain JavaScript. What is in the repository goes to the browser unchanged, nothing is compiled or bundled. The page is delivered by the same program that also receives the messages. That removes a second deployment, and page and interface have the same origin, that is, the same protocol, host and port.

It also makes one protection rule simple. A {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} tells the browser where it may load content from, and here its own origin is enough. The model's answers appear as plain text and not as HTML, and the server manages the conversation history, while the browser remembers only an identifier.

## Result

*Update of 11 December:* The decision was made on 10 December, and the interface was finished the day after. The result is a page with light and dark mode that also works at the width of a smartphone. Automated tests check, among other things, that the script talks only to our own interface and that the delivered files contain no key patterns. How the page looks and handles is something we check by hand in the browser.

The decision states its limit right away: a message list, input and notices work well this way, anything more needs a new decision. One occasion would be several views that have to show the same state, because a framework brings much for that which we would otherwise have to build ourselves.

**What I take away from this:** For an interface with one view and one endpoint, vanilla JavaScript without a build step can be enough, and a frontend toolchain that needs care is no longer required. If page and API come from the same origin, no CORS permissions are needed. The point at which the lean solution is no longer enough is best written into the decision itself.
