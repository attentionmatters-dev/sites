---
title: "klarflux"
seoTitle: "klarflux: job search with AI"
seoDescription: "klarflux finds the few matching roles among a great many job adverts. The AI compares them with my skills profile, the decision is mine."
outcome: "Finds the few relevant jobs among very many job adverts."
story:
  - label: "Starting point"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job offers, too few relevant matches, and a high manual effort in searching, assessing, and applying."
  - label: "Approach"
    text: "An AI-supported workflow that systematically collects job adverts, matches them against my skills profile, evaluates them, and supports the creation of tailored applications."
  - label: "Outcome"
    text: "klarflux helps me recognise suitable jobs and prepare applications. I am still working out the actual time saved."
example:
  id: "shadow-mode"
  title: "Example: When the filter was allowed to rule things out"
  text:
    - "klarflux compares what a job advert absolutely requires with my exclusion criteria, for example the amount of travel involved. At first, this filter only ran in shadow mode: it kept track of which jobs it would rule out and why. It did not change my selection."
    - "We then compared its judgements with my earlier decisions. For some of the jobs I had rejected, the filter would also have ruled them out. But whether it would be switched on depended on the other question: would it also have ruled out a job that I had kept?"
    - "In two test runs there was none, and only then did I switch it on. Two test runs do not guarantee anything, though. The ruled-out jobs are therefore listed separately with the respective reason. That way I can still check later whether I missed a suitable job. The filter never rules out anything I explicitly want to keep."
  links:
    - { label: "Decision on the filter", adr: "ADR-0032", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0032-must-have-check-against-approved-no-gos.md" }
    - { label: "Switch-over after the test runs", url: "https://github.com/attentionmatters-dev/klarflux/pull/258" }
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "Systematic job search with AI support."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/klarflux"
  name: "attentionmatters-dev/klarflux"
  stack: ["LLM engineering", "Evaluation", "Python"]
architecture:
  facts:
    type: "AI automation"
    runtime: "GitHub Actions"
    tech: "Python · Google Workspace APIs"
    model: "Claude Haiku 5.5"
    gdpr: "PII only when applying"
    cost: "… € / application"
  decisions:
    - { label: "Google Sheets as UI", adr: "ADR-0002", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministic pipeline, AI only for judgements", adr: "ADR-0004", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat model public", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  note: "How accurately klarflux selects will appear here once there is enough reviewed evidence for a completed period."
  quality:
    - { label: "No relevant jobs lost", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Target: ≤ 1 of 20 jobs wrongly ruled out" }
    - { label: "Daily run", norm: "ISO/IEC 25010", text: "Target: every scheduled run successful" }
    - { label: "Cost cap", norm: "ISO/IEC 25010", text: "Target: ≤ 15 € AI costs per month" }
  source: "Benchmark: precision and recall from information retrieval. The status shows whether the last run was exported no more than 26 hours ago."
sourceHash: "27d5b366d0721bdb"
machineTranslated: true
---
