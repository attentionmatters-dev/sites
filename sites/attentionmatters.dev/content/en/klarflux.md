---
title: "klarflux"
seoTitle: "klarflux: job search with AI"
seoDescription: "klarflux finds the few matching roles among a great many job adverts. The AI compares them with my skills profile, the decision is mine."
outcome: "Finds the few suitable roles among very many job adverts."
outcomeAccent: "the few suitable roles among very many job adverts."
story:
  - label: "Starting point"
    text: "I want to be in the right place, with the right people, at the right time."
  - label: "Problem"
    text: "Too many job adverts, too few relevant matches, and a lot of manual effort in searching, assessing and applying."
  - label: "Approach"
    text: "An AI-supported workflow that systematically collects job adverts, compares them with my competency profile, evaluates them, and supports the creation of tailored applications."
  - label: "Outcome"
    text: "klarflux helps me recognise suitable roles and prepare applications. I am still working out the actual time saved."
example:
  id: "shadow-mode"
  title: "Example: When the filter was allowed to sort things out"
  text:
    - "klarflux compares what a job advert requires as a must-have with my exclusion criteria, for example the amount of travel involved. At first, this filter only ran in shadow mode: it recorded which roles it would sort out and why. It did not change my selection."
    - "We then compared its judgements with my earlier decisions. For some of the roles I had rejected, the filter would also have sorted them out. But whether it could be switched on depended on the other question: would it also have sorted out a role I had kept?"
    - "In two test runs, there were none, and only then did I switch it on. Two test runs do not guarantee anything, though. The roles that were sorted out therefore appear in a separate list, each with the reason why. That means I can still check later whether I missed a suitable role. Anything I explicitly want to keep, the filter never sorts out."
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
    gdpr: "Registration, profile and application"
    cost: "… € / application"
  decisions:
    - { label: "Google Sheets as UI", adr: "ADR-0002", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministic pipeline, AI only for judgements", adr: "ADR-0004", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  hypotheses:
    - { state: "confirmed", text: "If you know what drives you, you discover suitable roles you would not have searched for." }
    - { state: "confirmed", text: "An application takes much less time: at most one hour instead of half a day.", note: "Own experience, not measured." }
    - { state: "refuted", text: "Roles from job emails can also be found on the employers' career pages." }
  source: "Precision: Share of the decided roles from the last 20 shortlists that I selected for application."
sourceHash: "419958a86dab21ad"
machineTranslated: true
---
