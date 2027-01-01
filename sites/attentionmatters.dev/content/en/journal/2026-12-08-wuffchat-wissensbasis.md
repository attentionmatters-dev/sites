---
title: "The knowledge moves out of Excel"
seoTitle: "Make expert knowledge from Excel traceable for an AI"
description: "Expert knowledge for an AI often sits in Excel. As text files under version control, every change is visible. Whether it is correct is still up to a human."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
sourceHash: "f5152fb69130cef7"
machineTranslated: true
---

## Context

When an AI answers with expert knowledge, I want to be able to look up what exactly that knowledge says and who changed it when. With WuffChat, the chatbot for dog owners, this was difficult. The knowledge sat in an Excel file, which the old version used to fill a database. For the new version it was to live as text in the repository, where every change is visible line by line.

## Approach

Nothing was allowed to change unnoticed during the move. So we copied nothing by hand and wrote [a small script](https://github.com/attentionmatters-dev/dogbot/pull/51) instead. It turns each worksheet into a Markdown file, a simple text file with headings. Together they contain 20 behaviours, 11 exercises, 17 breed groups, 503 breeds, the four instincts and six general topics.

This brought an error to light that is easy to miss in a spreadsheet. Each breed belongs to a group with a code such as “1.2”. Excel had taken these codes for dates, and so group 1.2 had become 1 February 2025. The script turns the date back into the code. If it still finds a date at the end, it stops instead of passing on the wrong value.

There was also a gap: for ten behaviours, the first aid was missing, the advice on what the human can do. We wrote drafts for these that only use exercises from the same knowledge base. No script can decide whether they are right.

Addendum from 11 December: I checked the ten drafts one by one, had two of them rewritten after my feedback, and [approved them all](https://github.com/attentionmatters-dev/dogbot/pull/78).

## Result

Since then, the text files have been the source, no longer the spreadsheet. Every change to them is a pull request: you can see who changed what and when, and compare the old and the new version before WuffChat works with it.

That alone does not make the knowledge correct. Versioning shows what has changed, and the checks in the script only find errors we look for. We even left typos in the headings on purpose, because the conversion was not meant to change the content along the way.

**What I take from this:** Expert knowledge for a language model belongs under version control as text (knowledge as code), so that every change can be checked in a review. The conversion should stop on unexpected values (fail fast), and approving the content remains the job of a human.
