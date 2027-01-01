---
title: "klarflux"
seoTitle: "klarflux: job search with AI"
seoDescription: "klarflux finds the few matching roles among a great many job adverts. The AI compares them with my skills profile, the decision is mine."
outcome: "Finds the few suitable jobs among very many job adverts."
outcomeAccent: "the few suitable jobs among very many job adverts."
story:
  - label: "Starting point"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job offers, too few relevant matches, and a lot of manual effort in searching, assessing and applying."
  - label: "Approach"
    text: "An AI-supported workflow that systematically collects job offers, compares them with my skills profile, evaluates them, and supports the creation of tailored applications."
  - label: "Outcome"
    text: "klarflux helps me spot suitable roles and prepare applications. I am still working out the actual time saved."
example:
  id: "shadow-mode"
  title: "Example: When the filter was allowed to sort things out"
  text:
    - "klarflux compares what a job advert requires as essential with my exclusion criteria, for example on travel. At first, this filter ran only in shadow mode: it recorded which jobs it would sort out and why. It did not change my selection."
    - "We then compared its judgements with my earlier decisions. It agreed with some of the jobs I had rejected and would have sorted them out too. But whether I switched it on depended on the other question: would it also have sorted out a job I had kept?"
    - "In two test runs there were none, and only then did I switch it on. Two test runs do not guarantee anything, though. The sorted-out jobs are therefore listed separately with the reason in each case. That way, I can still check later whether I missed a suitable job. The filter never sorts out anything I explicitly want to keep."
  links:
    - { label: "Decision on the filter", adr: "ADR-0032", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0032-must-have-check-against-approved-no-gos.md" }
    - { label: "Switch-over after the test runs", url: "https://github.com/attentionmatters-dev/klarflux/pull/258" }
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "AI-supported job search with a system."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/klarflux"
  name: "attentionmatters-dev/klarflux"
  stack: ["LLM engineering", "Evaluation", "Python"]
architecture:
  facts:
    type: "AI automation"
    runtime: "Container on fruehlux"
    tech: "Python · PostgreSQL"
    model: "Claude Haiku 5.5"
  decisions:
    - { label: "Google Sheets as UI", adr: "ADR-0002", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministic pipeline, AI only for judgements", adr: "ADR-0004", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat Model public", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  hypotheses:
    - { state: "confirmed", text: "If you know what drives you, you discover suitable roles you would not have looked for." }
    - { state: "confirmed", text: "An application takes far less time: at most an hour instead of half a day.", note: "Own experience, not measured." }
    - { state: "refuted", text: "Job adverts from job emails can also be found on employers' career pages." }
  source: "Precision: share of decided jobs from the last 20 shortlists that I selected for application."
sourceHash: "f5953c5f8c13a114"
machineTranslated: true
---
