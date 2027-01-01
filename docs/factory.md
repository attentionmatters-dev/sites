# Shared building blocks

- **Purpose:** What this repository shares with the other Attention Matters projects, where each building block comes from and whether it still matches its origin
- **Status:** Current
- **Date:** 2026-12-27

The shared scripts have their reference implementation and tests in [fruehlux](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/factory.md), the quality gate in [quality-gate](https://github.com/attentionmatters-dev/quality-gate). Check this list before changing a building block listed here, and update it in the same pull request.

**Status:** *same* (identical to the reference), *adapted* (same principle, project-specific content), *pending* (not built yet).

| Building block | Files | Reference | Status | Reason for deviation |
| --- | --- | --- | --- | --- |
| Hard rules and working agreement | `CLAUDE.md` | fruehlux | adapted | Rules on page texts, journal posts and the design system are specific to the website. |
| No tool attribution, commit identity | `CLAUDE.md`, `.claude/settings.json` | Klarflux via fruehlux | same | – |
| Public write guard (no open weaknesses in public places) | `CLAUDE.md` (hard rule 6), `SECURITY.md`, `tools/public_write_guard.py`, `.claude/settings.json` (hook) | fruehlux | same | – |
| Quality gate: lint, types, complexity, coverage, duplicates, shell scripts, workflows, action pins, file size, dependencies, commit hygiene, pull request title | `tools/gate.sh`, `.github/workflows/ci.yml` (version), `tools/*-exceptions.txt`, `pyproject.toml` | [quality-gate](https://github.com/attentionmatters-dev/quality-gate) | same | The exceptions are specific to the website. |
| Security analysis (CodeQL) | `.github/workflows/codeql.yml` | [quality-gate](https://github.com/attentionmatters-dev/quality-gate) | same | – |
| Public security rating | `.github/workflows/scorecard.yml`, badge in `README.md` | [quality-gate](https://github.com/attentionmatters-dev/quality-gate) | same | OpenSSF Scorecard, weekly. |
| Removal of tool attribution | `tools/strip_attribution.py`, `.github/workflows/strip-attribution.yml` | fruehlux | same | – |
| Actions pinned to commit SHAs, minimal workflow permissions | `.github/workflows/*.yml` | fruehlux | same | The quality gate enforces the pins. |
| Single check entry point | `tools/check.sh` | fruehlux | adapted | Builds the site and runs the checks for pages, texts and glossary, then the shared gate. |
| Secret scan in CI | `.github/workflows/ci.yml` | sites | same | halokline and the project template took it from here. |
| Pull request template | `.github/pull_request_template.md` | halokline | adapted | Asks for a look at changed pages in light and dark mode and on a phone width. |
| Pinned, checksum-verified check tools | `tools/install_hugo.sh`, `tools/tool-versions.env` | fruehlux | adapted | Hugo only. |
| Dependency updates | `.github/dependabot.yml` | fruehlux | adapted | GitHub Actions, the Docker base images and the Python tools of the checks. |
| Branch protection | `.github/rulesets/protect-main.json` | sites | same | Required checks *Checks*, *Commit hygiene* and *Secret scan*; CodeQL blocks new findings through a ruleset of its own, *codeql-main*. |
| Container image with smoke test | `Dockerfile`, `.github/workflows/image.yml` | DogBot, sites | adapted | Serves static pages with nginx. |
| Workflow, Definition of Ready and Definition of Done | – | Klarflux | pending | No `CONTRIBUTING.md`; the rules are in `CLAUDE.md`. |
| Quality goals, threat model | – | fruehlux | pending | Not written for this repository yet. |
