# Changelog

Notable changes to this library. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.6.0] - 2026-12-30

### Added

- Two new roles with four skills each, built from the O*NET task lists for those jobs. Office administrator: writing meeting minutes, planning business travel, organising shared files and comparing supplier quotes. Data analyst: cleaning messy data, defining business metrics, investigating metric changes and presenting data findings.
- `setting-service-level-objectives` for software developers: indicators users notice, targets, error budgets, burn rate alerts and a policy for when the budget is spent. 129 skills in all.
- Trigger cases for the nine new skills, and 63 held-out requests written by a different model from the descriptions alone. With the nine added, the other skills are found as often as before.
- Short, everyday requests in `evals/dev/short/` (233 that need a skill, 292 that need none) and `evals/heldout/short/` (230 and 493), about two per skill. The two sets were written by different models, from the skill descriptions alone; requests too close to an existing one were dropped. The validator checks them like the longer sets.
- 103 everyday requests in `evals/heldout/notes/` with notes on the same line, such as "Spell check this" followed by a client's feedback, or the notes first. None needs a skill: the set measures how often the notes bring up a wrong one. Written by a different model; 17 that a skill does cover were left out before measuring.

## [0.5.0] - 2026-12-26

### Added

- 21 agents in `agents/` for AI coding tools that support subagents, such as a code reviewer, a codebase scout, a debugger and a load tester. Each works in its own context, returns a short report and lists only the tools it needs. Every agent has trigger cases in `evals/agents/`, and the validator checks their format, tools, sections, style, risky text and names. See [agents/README.md](agents/README.md).
- Three skills: `delivering-a-change` and `shipping-a-pull-request` for software developers, and `editing-out-ai-writing-patterns` for writers.
- Two new roles with four skills each, built from the O*NET task lists for those jobs. Paralegal and legal assistant: summarising deposition transcripts, building case chronologies, drafting client status letters and indexing case documents, always for the supervising lawyer to review and decide. HR and recruiting: writing job descriptions, preparing structured interview guides, planning new-hire onboarding and answering employee policy questions strictly from the policy text supplied.
- Nine curated skills from [affaan-m/ECC](https://github.com/affaan-m/ECC): `database-migrations`, `typescript-patterns`, `golang-patterns`, `rust-patterns`, `error-handling`, `accessibility` and `seo` (MIT), and `quality-nonconformance` and `inventory-demand-planning` (Apache-2.0), in a new operations and supply chain category. 120 skills in all.
- Nine held-out requests for the first three new skills, and for the other 17: trigger cases, 50 dev and 41 held-out requests, each set written by a different model from the descriptions alone. Held-out requests too close to an existing request were dropped, never rewritten.

### Changed

- Curated skills may now carry corrections when a review finds a factual or code error. Each correction is listed in the skill's attribution note, and the website says so. Two are in this release: a Go example in `error-handling` that did not compile, and the success criterion `accessibility` cited for a visible focus indicator (2.4.7, not 2.4.11).
- `de-escalating-upset-customers` names the words upset customers' messages carry (furious, refund, shouting, swearing), so it is found for them.

## [0.4.0] - 2026-12-24

### Added

- A "Pick your skills" page on the website, for people who do not use a terminal: steps for Claude.ai and for ChatGPT, Gemini or other assistants, then every skill by role with a download link.
- A ready-to-upload zip for every skill, original and curated, for Claude.ai and Claude Desktop (open Customize, then Skills, then Add, then Upload skill), plus one zip per role holding that role's skill zips. Each skill page links to its zip. The website build writes them to `docs/downloads/`, identical on every build with the same Python and zlib.
- An opt-in commit message check for contributors: `git config core.hooksPath .githooks` makes git check each message for a Conventional Commits first line of at most 72 characters and for hidden characters.

## [0.3.0] - 2026-12-23

### Added

- Trigger cases for every skill in `evals/triggers/`: twelve requests that should load each skill (half of them short, everyday wording) and six near misses that should not, many aimed at the skills each one is most often confused with, so tools that pick skills automatically can be measured and can learn everyday wording.
- The validator requires trigger cases for every skill and checks their shape.
- A dev set in `evals/dev/`: 264 requests written independently of the trigger cases, two per skill plus 60 that need no skill. Tools never learn from them, but they may inform decisions such as which skills to sharpen. Two requests that named the removed `java-architect` now expect `spring-boot-engineer`, and one that named `sre-engineer` now expects `observability-and-instrumentation`.
- A held-out set in `evals/heldout/`: 293 requests written from the skill descriptions alone, by a writer that never saw an example request, one to three per skill plus 34 that need no skill. It is only for measuring, never for deciding anything. Requests too close to a trigger case or dev request were removed (word overlap of 0.6, or 0.5 for requests of eight words or fewer), as were five whose expected skill a review found debatable; none were rewritten. The validator checks every dev and held-out entry names a real skill or `none`, and rejects a held-out request that is also a `should_trigger` example or a dev request.
- The validator flags prompt injection (text telling an AI to ignore its instructions, hide things from the user or reveal its system prompt) anywhere, and commands that run downloaded code or recursively delete an absolute path or the home folder: errors in original skills, warnings in curated ones. It reads scripts, HTML and other text files in a skill folder, skips installed packages such as `node_modules`, and reports a file that is not UTF-8.
- A Code of Conduct (Contributor Covenant 2.1), a privacy section on the licence page, and a fuller professional disclaimer.
- CI reports the library's token cost on each run's summary page.
- `terse/descriptions.yml`: a shorter description for every skill (at most 30 words), for tools that list every skill. Listing all of them would cost about 4,700 tokens instead of about 11,500. Each is marked `use: plain` until Titrate's A/B test shows it is as accurate as the plain description; the first run with a free model answered too few requests to decide. The validator flags a terse form whose description has changed since it was written.

### Changed

- Repository tooling moved from `scripts/` to `tools/`.
- Tests run on Linux and Windows for every push and pull request. macOS runs in its own workflow, weekly, on release tags and on demand, because its runners can queue for hours.
- Every CI job has a time limit, and a new push to a pull request cancels its older run.
- Clearer descriptions, in the words people actually use, for understanding-difficult-concepts, debugging-systematically, drafting-difficult-emails and planning-user-interviews. Claude reads these to decide when to load a skill. These, and clearer trigger cases for drafting-difficult-emails, planning-user-interviews and planning-electrical-troubleshooting, came from trigger-case and dev results, never from the held-out set.

### Removed

- `java-architect`: it covered the same ground as `spring-boot-engineer` (same upstream author, same topics). Use `spring-boot-engineer`.
- `sre-engineer`: tools that pick skills could rarely find it, and its requests went to `observability-and-instrumentation`, `writing-incident-postmortems` and `cloud-architect`. Curated skills stay only if they pass their trigger evals. The upstream skill remains available at Jeffallan/claude-skills.

## [0.2.0] - 2026-12-23

### Added

- `scripts/measure.py` estimates what the library costs an agent in context: tokens every session pays at startup, and tokens to load one skill.
- Tests for the repository scripts, run in CI on Linux, Windows and macOS.
- The validator now flags hidden characters (zero-width, bidirectional and tag characters) that can disguise text an agent will read, and real home folder paths.
- Optional blocked terms: names that must never appear in the repo, read from a private `.blocked-terms` file or the `BLOCKED_TERMS` CI secret. Errors name the file and line, never the term.
- CI lints Python with ruff and scans the full history for secrets with gitleaks.

### Fixed

- The skills table in the README escapes skill and role titles, so a `|` in a title no longer breaks it.

### Changed

- `LICENSE` now holds the standard MIT text so GitHub detects the licence. The README licence section still says which licence covers what.
- Line endings are kept as LF on every platform, so scripts run unchanged in WSL and Linux.

## [0.1.0] - 2026-12-06

### Added

- 71 original skills across 18 roles, each as an Agent Skill (`SKILL.md`) and a portable prompt (`PROMPT.md`).
- 31 curated third-party skills, pinned to upstream commits, with licences and attribution.
- Validator, index and website builders, and CI that checks every skill on each push.

[Unreleased]: https://github.com/invincible2511/ai-skills-library/compare/v0.6.0...HEAD
[0.6.0]: https://github.com/invincible2511/ai-skills-library/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/invincible2511/ai-skills-library/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/invincible2511/ai-skills-library/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/invincible2511/ai-skills-library/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/invincible2511/ai-skills-library/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/invincible2511/ai-skills-library/releases/tag/v0.1.0
