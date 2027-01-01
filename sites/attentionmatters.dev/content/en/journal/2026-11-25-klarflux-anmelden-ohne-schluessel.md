---
title: "An ID instead of a key"
seoTitle: "GitHub Actions and Google Cloud: sign in without a key"
description: "Workload identity federation: how a pipeline accesses Google Cloud without a stored key, using an ID card for each run that Google checks and that expires."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "3dad36c378915909"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux, an AI-supported application for the job search, is meant to read files from a folder in Google Drive, automatically in GitHub Actions, that is, on someone else’s computer and without me being there.

The usual way would be a key for a service account, that is, a Google account for programs instead of people, stored in GitHub. That is like a front door key you leave with the neighbour: it works for anyone who gets hold of it, and it keeps working until someone changes the lock.

## Approach

Instead, we set up workload identity federation, a method I admittedly did not know before. Access takes three steps:

1. **ID card:** A run that is set up for it receives a short-lived, signed ID card from GitHub. It says which repository the run comes from, that is, which code store.
2. **Check:** Google checks the signature and a condition that I have set. Only runs from exactly this repository get in.
3. **Access for a limited time:** Only then does the run receive access, which expires after a short time.

The ID card only says who is at the door. What they may do is a second decision. The service account has no roles of its own in the cloud and only sees what I have explicitly shared with it.

## Result

For access to Google, there is no permanent key in GitHub that someone could steal or that I have to renew. That is not entirely without risk. Anyone who gets their own code into a workflow that may request the ID card and meets the condition at Google can also use it. So the protection shifts to who is allowed to change something there.

Something else came to light during the setup. Our access check reported success although Google had rejected the request. It [now fails when the access fails](https://github.com/attentionmatters-dev/klarflux/pull/56).

Two more stumbling blocks: Google Drive does not suggest service accounts when you share something, so you have to type the address in full. And if the ID of the folder is not exactly right, Google only reports that nothing was found.

**What I take away from this:** Workload identity federation with {{< g "oidc" >}}OIDC{{< /g >}} tokens replaces long-lived service account keys in the pipeline. The condition on your own repository is part of it, and so are as few permissions as possible for the service account. And every access check needs a negative test that shows it can fail.
