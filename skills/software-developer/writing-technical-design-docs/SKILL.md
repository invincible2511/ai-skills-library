---
name: writing-technical-design-docs
description: Turns a feature idea or problem statement into a technical design document with goals, options and trade-offs, a chosen approach, rollout plan and risks. Use when an engineer needs to write a design doc, RFC, technical spec or engineering proposal before building, wants implementation options compared honestly, or needs sections on data model, API changes, migration, rollout, rollback and open questions ready for review by colleagues.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing technical design docs

Helps an engineer turn a feature idea into a design document reviewers can decide on: why the work is needed, what is in and out of scope, the realistic options and their trade-offs, the chosen approach in enough detail to build, and how it will be rolled out safely. A good design doc makes disagreement cheap before code is written.

## When to use

- A change is big enough that several people must agree first: a new service, schema change, public API, cross-team dependency or migration.
- An engineer has an idea and rough notes and needs a reviewable document.
- A team wants options compared honestly rather than one proposal defended.
- A draft doc exists and needs its gaps found.

## When not to use

- Small, reversible changes that a pull request description explains well enough.
- Product requirements with no technical decisions yet. Settle what users need first; the design doc answers how.
- Recording one narrow decision that has already been made. A short decision record fits better.
- Security, compliance or capacity sign-off. The doc raises these; specialists decide.

## Inputs to ask for

1. The problem: who is affected, what happens today, and why it matters now.
2. Requirements or the product brief, with hard constraints (deadline, budget, compliance, performance targets).
3. The current system: relevant services, data stores, APIs, and how the affected flow works today.
4. Ideas already considered, including rejected ones and why.
5. Scale expectations: request rates, data volumes, latency targets, if known.
6. Teams and systems affected, and who must review or approve.
7. The organisation's design doc template, if there is one. Use it instead of the default.

If the user has no numbers, do not invent them. Record them as explicit assumptions or open questions.

## Steps

1. **Write the problem before the solution.** Two short paragraphs: the situation today with a concrete example, and the cost of not acting. If the user cannot state the problem without describing a solution, ask questions until they can.
2. **Set goals and non-goals.** Goals are checkable outcomes, not activities. Non-goals name tempting adjacent work this design will not do, so reviewers do not argue about it.
3. **Lay out two to four real options.** Always include "do nothing or the minimal change" as a baseline. For each: a short description, how it meets each goal, cost to build, cost to operate, risks, and what it makes harder later. Do not invent weak options to make the favourite look good.
4. **Compare, then decide.** Put the options in a table. State the chosen option and the deciding trade-off in one or two sentences, and what evidence would change the decision.
5. **Detail the chosen approach.** Components and responsibilities; the main flow step by step; data model changes (fields, tables, indexes, retention); API changes (endpoints, request and response shapes, errors, versioning, backward compatibility); failure modes when each dependency is slow, down or returns bad data.
6. **Cover cross-cutting concerns briefly.** Security and privacy (what data, who can access it, authorisation), observability (the logs, metrics and alerts that show it works), performance and cost, accessibility and localisation for anything user-facing. Write "not affected" with a reason rather than dropping a heading.
7. **Plan the rollout.** Deployable steps in order, migration and backfill, feature flags, success signals, and a rollback for each step. Call out any step that cannot be rolled back.
8. **List risks and open questions.** Each risk with likelihood, impact and mitigation. Each open question with who can answer it and what it blocks.
9. **Self-check.** Could a reviewer new to the system follow the problem section? Does every goal map to part of the design? Is every number sourced or marked as an assumption? Can it be read in one sitting? Cut background that does not affect the decision.

Use [design-doc-template.md](design-doc-template.md) as the default structure.

## Output format

A markdown document following the template, opening with:

```markdown
# [Feature name]: design

**Status:** draft | in review | accepted | superseded
**Author(s):** ...  **Reviewers:** ...  **Last updated:** ...

**Summary:** the problem, the chosen approach and the main trade-off, in one paragraph.
```

Then: Context, Goals, Non-goals, Options considered (with comparison table and decision), Proposed design, Data changes, API changes, Cross-cutting concerns, Rollout and rollback, Testing, Risks, Open questions.

## Example

**Input:** "Users want to export their transaction history as CSV. Today support runs a manual query on request. Some users have around 200k transactions. Monolith API with a relational database. Wanted this quarter."

**Output (abridged):**

**Summary:** Add self-serve CSV export of transaction history. Exports run as background jobs that write a file to object storage and notify the user with a time-limited download link. Chosen over a synchronous streaming endpoint because the largest histories risk request timeouts and long-held database connections.

**Goals:** Users can export their full history without contacting support. Exporting the largest current account does not measurably affect checkout latency.
**Non-goals:** Other file formats. Scheduled recurring exports. Admin exports across accounts.

| Option | Largest accounts | Build cost | Operating cost | Main risk |
|--------|-----------------|------------|----------------|-----------|
| A. Do nothing (support runs query) | Works, slowly | None | Support time per request | Manual handling of personal data |
| B. Synchronous streaming endpoint | Timeouts likely; to be measured | Low | Long-held connections | Load on the primary database |
| C. Background job, stored file, link | Works | Medium | Job queue, file lifecycle | Link leakage; mitigated by expiry and a login check |

**Decision:** C, because it isolates heavy reads from user-facing requests. Revisit B if measurement shows the largest export finishes well inside the request timeout.

**API changes:** `POST /exports` returns 202 with a job id; `GET /exports/{id}` returns status and, when ready, a download URL. New `export_jobs` table: id, user_id, status, created_at, file_key, expires_at.

**Rollout:** behind a flag for internal accounts, then a small share of users, then everyone. Rollback: switch off the flag; jobs in flight finish or expire.

**Open questions:** Can export queries use a read replica? (Platform team; blocks the query design.) How long should files be kept? (Privacy lead.)

## Limits and safety

- The doc supports a team decision. It does not replace review by the owners of affected systems, or security, privacy and legal review where the organisation requires it.
- Never invent performance figures, costs, service limits or regulatory requirements. Mark them as assumptions or open questions and say who should confirm them.
- Rules on data retention, consent and cross-border transfer vary by country and sector. Flag personal data handling for the organisation's privacy lead to check against local rules.
- Do not paste confidential architecture, credentials, internal hostnames or customer data into an assistant your organisation has not approved. Describe systems generically where needed.
