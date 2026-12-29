---
title: "How do you notice errors that do not produce an error message?"
seoTitle: "Finding silent failures in a pipeline with health checks"
description: "A run can be green although one step delivered nothing. How a health check reports this, and why the discarded items need checking too."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
sourceHash: "a4cd13be4c1b674a"
machineTranslated: true
---

## Context

A run without an error message is not yet a good run. klarflux is software that collects and pre-sorts job ads every day. One of its steps was meant to look up the full text of ads that came from email alerts. It ran every day without an error and still [did not look up a single text](https://github.com/attentionmatters-dev/klarflux/pull/299), because it did not see the ads from the alerts at all. From its point of view there was nothing to do. Nobody reports such silent failures.

In a factory, that would be a conveyor belt that keeps running without anything arriving at the end. Good factories therefore check two things: at the end of the belt, someone counts whether the expected quantity arrives, and someone takes samples from the reject bin to see whether good parts ended up there.

## Approach

For the counter at the end of the belt, we built a [health check](https://github.com/attentionmatters-dev/klarflux/pull/309). After every run, it compares what important steps delivered with what the inputs led us to expect. If the day's alerts contained ads, for example, and the step sees none of them, that is a finding. The run then counts as *partial*, meaning partially failed, and the summary names the expected numbers. What matters is that the comparison starts from the inputs of the whole run. Asking the step itself would not have helped, because it believed that everything was done.

For the reject bin, we set up a [weekly sample](https://github.com/attentionmatters-dev/klarflux/pull/314), and it has two parts. The code makes the selection: it marks up to 20 discarded ads per week, and with the same underlying data the selection within a week is always the same. The assessment is a separate step: Claude goes through the marked ads, and only what the user confirms counts as a wrongful exclusion, that is, an ad that should have stayed. It is stored together with the rule that caused it.

## Result

With the health check, the failure from the example would have set the very first affected run to *partial*. But it only finds what there is a rule for. A step that delivers too little instead of nothing can still slip through.

The sample has limits too. A marked ad says nothing until someone has assessed it, and 20 ads show a direction rather than proof.

**What I take from this:** Silent failures are found by a health check that compares outputs with expectations derived from the inputs. Error handling alone is not enough. And anyone who filters also needs a sample of what was discarded, because only then can {{< g "precision-und-recall" >}}recall{{< /g >}} be estimated.
