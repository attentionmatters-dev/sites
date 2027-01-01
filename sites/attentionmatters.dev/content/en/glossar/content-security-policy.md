---
title: "Content Security Policy"
seoTitle: "What is a content security policy (CSP)?"
description: "A content security policy (CSP) tells the browser where a web page may load scripts, images and styles from. What it prevents and what it does not."
match: ["Content Security Policy"]
sourceHash: "2bd48de748c226d5"
machineTranslated: true
---

A content security policy, or CSP for short, is a rule that a website gives the browser as an HTTP header. It sets the addresses from which the page may load scripts, images, styles (CSS) and other content. Whatever the rule does not allow, the browser blocks, even if it is in the source code of the page.

It is like a guest list at the entrance to an event. If you are not on it, you do not get in, no matter how convincing you look.

This website, for example, only allows content from its own address. If someone accidentally includes a font or a script from a third-party server, the browser loads neither. Under this rule, the browser does not run scripts that someone injects directly into the source code either.

But a CSP is no substitute for a carefully built page. It does not stop foreign code from getting into a page, and a rule that is too generous hardly protects at all. That is why it is only an additional layer.

WuffChat, my public chatbot, has two: the chat page never displays the visitors’ texts and the language model’s answers as code, but as plain text. Behind that is a CSP of its own, in case this ever fails. How the two work together is shown in the post [How do you find the weak spots in your own system?](/en/journal/2026-12-20-bedrohungsmodelle/)
