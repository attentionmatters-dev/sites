---
title: "How it all fits together"
seoTitle: "The architecture of Attention Matters at a glance"
seoDescription: "One picture shows how WuffChat, klarflux and the website run on the platform fruehlux, and how changes get there."
description: "Each of my projects has its own repository. How they work together is not obvious from that. This picture shows the whole. The underlined names lead into the details."
layout: "landscape"
area: "projects"
slug: "architecture"
sourceHash: "2f71e3f41e2bc8c6"
---

## One way for every change {#weg}

I define the goal and the architecture, and Claude writes the code. Because we both make mistakes, every change goes through automated checks before it is delivered. The rules for this are defined across all projects.

## Keeping the pictures up to date {#bilder}

The first architecture pictures were drawn by hand and, admittedly, soon out of date: klarflux already had a web app of its own, but the picture did not show it yet. So we built a small program that generates the pictures and compares them with the code every day. New or removed building blocks are reported automatically.
