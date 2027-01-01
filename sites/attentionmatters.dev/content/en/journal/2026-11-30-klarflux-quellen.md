---
title: "Each source knows something different about a job"
seoTitle: "Poor AI judgements: is it the model or the data?"
description: "When an AI judges data poorly, look at the source first: does it even contain what the model is supposed to judge? A comparison from klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
sourceHash: "0b127c994bb8b17d"
machineTranslated: true
---

## Context

When an AI judges poorly, the model quickly comes under suspicion. Before that, a simpler question is worth asking: did the data even contain what it was supposed to judge?

At klarflux, software for the job search, the answer was no at first. A language model is meant to assess there whether a job fits the user's profile. The first source was e-mail alerts from LinkedIn, and they name only title, employer and location. But "Senior Consultant, Berlin" does not tell you what someone does there all day. So the model judged titles and not jobs.

## Approach

That is why we did not swap the model but [compared the sources](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0023-first-full-text-source.md): do they deliver the full text of the posting, and is automated reading allowed?

It is like witnesses to an accident. One only heard the bang, the other stood right next to it. Questioning the first one for longer does not help much.

E-mail alerts contain only the key data, and klarflux does not read the pages of portals such as LinkedIn automatically, because their terms of use forbid it. The employers themselves know more. Some career sites offer a directory of their open jobs that is meant for programs, and the full text is there, often in a uniform, machine-readable format (schema.org). Several systems that companies use to manage their applications also have open interfaces for this.

That fits a rule that had already been set before ([ADR-0019](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0019-aggregators-and-origins.md)): a portal gives the hint about a job, the original at the employer is what counts.

## Result

At the end of November klarflux reads several kinds of sources that bring the full text with them. Each format has its own reader, so another employer with a known format usually needs no new code.

We already know of two gaps. Jobs from alerts still come without text. And the sources write different things for the location, sometimes "Remote", sometimes just a country, sometimes several cities.

We have not yet measured how much better the judgements become with the text. The comparison only shows which source gives the model enough to read. Even with complete data it can still be wrong, and then it is the turn of the model or the instruction.

**What I take away from this:** Before changing the model comes a check of data quality, starting with completeness: does every record contain the details the model is supposed to judge by? Official interfaces and structured data following schema.org (JobPosting) are more likely to deliver them than a short hint by e-mail, and one adapter per format keeps data integration manageable.
