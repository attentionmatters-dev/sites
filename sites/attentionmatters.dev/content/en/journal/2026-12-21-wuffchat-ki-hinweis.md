---
title: "How can you tell that you are talking to an AI?"
seoTitle: "AI notice under the EU AI Act: test and monitoring"
description: "The EU AI Act requires transparency for chatbots. How WuffChat tests its AI notice before delivery and checks it every minute in operation."
date: 2026-12-21
publishDate: 2026-12-23T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "eu-ai-act", "transparenz", "monitoring", "prometheus", "synthetic-monitoring"]
sourceHash: "ce50348c304d47a3"
machineTranslated: true
---

## Context

Anyone talking to a chatbot should know that no human is answering. Art. 50 of the EU AI Act is about this transparency, too, and that was the reason to safeguard the notice technically. At WuffChat, my chatbot for dog owners, this matters to me in particular, because the one answering there is Balu, a dog who tells things from his own point of view.

Building in the notice once is easy. But it can disappear again with the next change to the page without anyone noticing. It is like the sign at the emergency exit: someone has to check regularly whether it is still hanging there.

## Approach

The notice stands above the conversation, before the first message. It is in German and says that Balu is an AI and not a human, and that his answers do not replace a visit to the vet. I approved the wording. It is checked in two places.

Before delivery, a test checks that the page contains the sentence "Balu ist eine KI" ("Balu is an AI") and that it comes before the chat area. In operation, [a probe](https://github.com/attentionmatters-dev/fruehlux/blob/main/monitoring/blackbox/blackbox.yml) loads the real page from outside and looks for the same sentence. If it is missing for 30 minutes, I get an alert on my phone. This kind of monitoring is called synthetic monitoring: a program checks what a visitor would get.

The first version of the probe had a flaw. It ran every 15 minutes, but Prometheus, which stores the results, regards a reading as stale after five minutes in the default setting used here. Between two rounds it therefore looked as if nobody had checked. And because missing data deliberately counts as a problem, the alert could have come although the sign was hanging. Since then the probe has run every minute.

## Result

The test is meant to prevent a change from removing the notice. The probe is meant to report it if the notice is missing on the real page anyway. It only loads the page and starts no conversation.

Both checks look for a sentence in the source of the page. Whether it is easy to read and whether visitors notice it, they cannot tell, a person has to look at that. And they certainly do not answer whether an application meets all obligations of the AI Act.

**What I take away from this:** A requirement such as transparency is more likely to stay fulfilled if it is checked automatically, before delivery as a test and in operation as synthetic monitoring. If an alert rule treats missing data as an error, the probe has to run more often than Prometheus, with its own setting, considers a reading current.
