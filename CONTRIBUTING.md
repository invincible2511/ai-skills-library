# Contributing

Thank you for helping. The best contributions come from people who do the work: a nurse manager who knows what a front desk actually needs, a technician who knows which check to run first. This guide explains what a skill must contain and how to check it before opening a pull request.

## What makes a good skill

- **One concrete, repeatable task.** "Write test cases from a user story" is a skill. "Help with testing" is not.
- **Real expertise in the steps.** The steps should carry the judgement an experienced person brings: what to ask first, what people usually miss, when to stop. Do not explain things any capable assistant already knows.
- **No invented facts.** Never state statistics, laws, prices, specifications, standard numbers or citations unless they are well established and stable. When a rule varies by country or organisation, say so and tell the user to check.
- **Honest limits.** Every skill says when not to use it, what it cannot do, and where a qualified professional must take over.
- **Privacy by default.** Every skill reminds the user not to paste personal or confidential data, and is designed to work with placeholders or anonymised input.
- **Distinct from existing skills.** Check the index first. Improve an existing skill rather than adding a near duplicate.

## Folder layout

```text
skills/<role>/<skill-name>/
  SKILL.md      required
  PROMPT.md     required
  *.md          optional supporting files (templates, checklists), each starting with an H1
```

- `<skill-name>` is kebab-case, preferably a gerund phrase (`writing-bug-reports`), at most 64 characters, unique across the whole library, and without the words "claude" or "anthropic".
- New roles need an entry in `skills/roles.yml`.
- Do not edit `skills/<role>/README.md` or the index tables in `README.md` by hand. Run `python tools/build_index.py`.

## SKILL.md template

```markdown
---
name: writing-bug-reports
description: Turns rough notes about a defect into a clear, reproducible bug report with steps, expected and actual results, and severity. Use when a tester, developer or support agent has found a problem and needs to report it, or when asked to write, improve or triage a bug report or issue.
license: CC-BY-4.0
metadata:
  author: Your Name
  version: "1.0"
---

# Writing bug reports

One to three sentences on what this skill produces and why.

## When to use
## When not to use
## Inputs to ask for
## Steps
## Output format
## Example
## Limits and safety
```

Rules for the front matter, which follow the [Agent Skills specification](https://agentskills.io/specification):

- `name` must match the folder name exactly.
- `description` is written in the third person, says what the skill does and when to use it, and includes words a person would use when asking for the task. It must be under 1,024 characters (aim for 250 to 600) and must not contain angle brackets. Its first sentence is reused as the summary in indexes and search results, so keep that sentence under 160 characters and avoid abbreviations such as "e.g." in it.
- `license` is `CC-BY-4.0` for contributions to `skills/`.

Rules for the body:

- Use exactly the seven `##` sections above, in that order. Keep the body under 500 lines; most skills need 80 to 170.
- Write the steps as instructions to the assistant, numbered, with a self-check where it helps.
- The example uses invented, generic details. Never use real people, real companies presented as clients, or real customer data.
- Link supporting files with relative links, one level deep: `[checklist.md](checklist.md)`.

## PROMPT.md template

````markdown
# Writing bug reports: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block.

```text
You are ...

Inputs:
[PRODUCT AND VERSION]
[WHAT HAPPENED]

Please:
1. ...
```
````

The prompt must stand on its own: it cannot refer to `SKILL.md` or supporting files. Use exactly one fenced `text` block.

## Style

- Plain, specific, mature. No emoji, no hype words, no exclamation marks.
- Sentence case headings. British spelling, consistently.
- No em dashes or en dashes; use commas, colons, brackets or full stops.

## Trigger cases

Every skill needs `evals/triggers/<skill-name>.yml`. It holds requests a person might type that should load the skill, and near misses that should not. Tools that pick skills automatically are tested against these files.

```yaml
skill: <skill-name>
should_trigger:          # at least 6 (aim for 12), in everyday words, at least half not reusing the skill's own wording
  - "I need to chase a client who still has not paid"
should_not_trigger:      # at least 4: requests for a related skill, or for no skill at all
  - "Summarise this email thread into action items"
```

### Dev and held-out requests

Both hold requests that each name the skill they need or `none`, in the same format.

- `evals/dev/` may inform decisions, such as which skills need sharper descriptions or more examples. Never copy its requests into trigger cases or routing examples.
- `evals/heldout/` is only for measuring how well a tool picks skills for wording it has never seen. Never use it to decide anything, and never copy from it. New held-out requests should come from someone who has read only the skill descriptions. The validator rejects a held-out request that is also a `should_trigger` example or a dev request.
- `short/` inside each of them holds short, everyday requests, two per skill, and messages that need no skill. They are measured on their own, because a short request gives a tool much less to go on.

```yaml
- prompt: "Our supplier shipped the wrong order again and I need to write to them firmly"
  expect: drafting-difficult-emails
- prompt: "What is the capital of Peru?"
  expect: none
```

## Terse descriptions

`terse/descriptions.yml` holds a shorter form of each skill's description (at most 30 words) for tools that list every skill at the start of a session. A terse form is used only where an A/B test showed a model picks skills at least as accurately with it as with the plain description (`use: terse`); elsewhere the plain description stays (`use: plain`).

```yaml
- skill: drafting-difficult-emails
  source: "1a2b3c4d5e6f"   # first 12 hex digits of the SHA-256 of the description it was written from
  terse: "Drafts hard emails and messages like saying no, chasing replies, apologising or bad news, offering two tone variants with subject lines."
  use: terse
```

If you change a skill's `description`, the validator reports its terse form as out of date. Rewrite the terse form to match, set `source` to the value the validator message gives, and set `use: plain`: a rewritten terse form is not used until the next A/B run shows it is as accurate. A new skill may omit its terse entry; the plain description is used until one is added.

## Curated skills

To propose a third-party skill for `curated/`, confirm that its upstream licence is MIT, Apache-2.0, BSD, ISC, CC BY 4.0 or CC0, verified in the upstream repository. Copy the folder unmodified, add the attribution note at the top of the `SKILL.md` body (if a review finds a factual or code error, fix only that and list it in the note after "Changes: this note, and corrections to"), add the upstream `LICENSE` (and `NOTICE` for Apache-2.0 when present), and add an entry to `curated/sources.yml`. Skills under other licences can be added to `curated/further-reading.yml` as links only.

## Agents

An agent is one file, `agents/<agent-name>.md`, for AI coding tools that hand a self-contained task to a specialist. Its name follows the skill name rules and must not match any skill.

```markdown
---
name: code-reviewer
description: "Reviews a diff or pull request for correctness, edge cases and missing tests in its own context; returns ranked findings with file and line references."
tools: [read, search, shell]
license: CC-BY-4.0
---

One paragraph: the role, and why it works in its own context.

## How
## Return
## Limits
```

- `description` says what the agent does, when to use it and what it returns, in 120 to 400 characters. Quote it, since it often holds a colon.
- `tools` lists only what the agent needs, from `read`, `search`, `edit`, `shell`, `web` and `mcp` (any MCP tools the person has, such as a browser automation server). An agent that reviews or investigates never gets `edit`. Titrate turns these into each tool's own names.
- Keep the body to 60 lines or fewer, and do not name specific models or other skills; an agent may say "if a skill fits the task, follow it".
- Every agent needs `evals/agents/<agent-name>.yml`, in the same format as skill trigger cases but starting with `agent: <agent-name>`. Its near misses should belong to other agents. Titrate tests that the requests pick the right agent.

## Checks

```bash
pip install -r requirements-dev.txt
python tools/build_index.py
python tools/validate.py
python -m pytest -q tests
ruff check tools tests
python tools/build_docs.py
cd web && npm ci && npm run build    # needs Node 22.23.4 or newer
```

The same checks run in CI on every pull request, plus a secret scan. To block names of your own (an employer, a client), list them one per line in a `.blocked-terms` file at the repository root; it is gitignored. Content contributions are accepted under CC BY 4.0, and code contributions under MIT.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/): a first line such as `feat(teacher): add a skill for parent emails`, at most 72 characters, then a blank line and any detail. To have git check each message as you commit, opt in once per clone with `git config core.hooksPath .githooks`.
