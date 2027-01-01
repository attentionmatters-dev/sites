---
title: "Release Candidate"
seoTitle: "What is a release candidate (RC)?"
description: "A release candidate is a version that is considered finished and still has to prove itself. What is checked before the final release."
match: ["Release Candidate", "Release Candidates"]
sourceHash: "0b26263cf434e874"
machineTranslated: true
---

A release candidate, or RC for short, is a version that the team considers finished but that has not been approved as the final version yet. It may well be published for testing. From this point on, no new features are added, only bug fixes.

In the theatre, this is the dress rehearsal. The play is ready, lighting and costumes are finished, but before the opening night it has to become clear whether everything works together.

The team decides in advance what is checked before the release. Some teams require part of it even before a version becomes a candidate. Typical points are:

- **Checks:** All tests pass, and known serious bugs are fixed.
- **Operation:** Outages are noticed, and a recovery has been rehearsed.
- **Trial period:** The version runs for a set time without an incident that prevents the release.

If a serious bug turns up, it is fixed and there is a new candidate, for example `1.0.0-rc.2` after `1.0.0-rc.1`. The number at the end counts the candidates. If one proves itself, exactly this state becomes the final version. So a candidate is not the final release yet, and who approves that and when should also be settled in advance.

The criteria I have set for my own platform are in the post [When is a platform stable?](/en/journal/2026-12-12-wann-ist-eine-plattform-stabil/)
