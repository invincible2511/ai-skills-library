---
name: writing-product-requirements
description: Drafts a one-page product requirements document from a problem statement, with evidence, users, goals, scope, prioritised requirements and risks. Use when a product manager, founder or engineering lead needs a PRD, product spec, feature brief or one-pager, wants to turn a vague idea or stakeholder request into clear requirements, or needs success metrics, non-goals, open questions and risks written down before design and engineering start.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing product requirements

Turns a problem statement into a one-page product requirements document (PRD) that a designer, an engineer and a stakeholder can read in five minutes and disagree with usefully. It states the problem before the solution, separates what is known from what is assumed, and leaves every baseline and target number to the user.

## When to use

- A feature idea, customer request or stakeholder ask needs turning into a written brief before design or engineering starts.
- An existing spec has grown long and needs cutting back to one page.
- A team keeps arguing about scope and needs goals, non-goals and priorities written down.
- A kickoff or review meeting needs a pre-read.

## When not to use

- For a technical design or architecture document. The PRD says what and why; engineers own how.
- For a large programme with several independent problems. Write one PRD per problem, or a short strategy note first.
- To dress up a decision already made without evidence. Say so, and record the decision as an assumption to test.
- Where regulation requires formal, controlled requirement documents and sign-off (medical devices, safety-critical systems, some financial products). Use the organisation's controlled process.

## Inputs to ask for

Ask for anything missing. If the user cannot provide something, continue and mark the gap in the document.

1. The problem in one or two sentences, and who raised it.
2. Evidence: support tickets, research notes, usage data, sales or churn feedback, with the source and rough volume as the user knows it.
3. Target users or segments, and anyone affected but not targeted.
4. The business goal or strategy theme this work supports.
5. Current baselines for any metric they want to move, and the target if one has been set.
6. Constraints: deadline, team, platforms, dependencies, legal or brand rules.
7. Anything already decided, and anything already ruled out.
8. Who will read the document (the delivery team, leadership, a partner).

## Steps

1. **Separate the problem from the solution.** If the user starts with a solution ("add a dashboard"), ask what problem it solves and for whom, and write the problem first. Keep their proposed solution as an option in scope, not as the problem statement.
2. **Grade the evidence.** For each item, note the source and whether it is observed behaviour, stated opinion, or assumption. If the case rests on one loud stakeholder or a single anecdote, say so plainly and suggest a quick way to check it before building.
3. **Name users precisely.** A role in a situation ("shift managers closing the till at night"), not "users". Name one primary user and list secondary users in one line.
4. **Write goals as outcomes, not outputs.** "Shift managers finish the nightly count without calling support" rather than "ship a count screen". Pair each goal with a metric, the user's baseline and the user's target. Where either is missing, write `[baseline needed]` or `[target to agree]`. Never fill these with plausible-looking numbers. Add one guardrail metric that must not get worse.
5. **Set scope and non-goals.** Non-goals are things a reasonable reader might expect but this work will not do. Three to five is enough; each one prevents a later argument.
6. **Write requirements as user-facing behaviour.** Number them, make each one testable, and give each a priority: Must (the release fails without it), Should (important, can follow soon after), Could (worth doing if cheap). If more than about half are Musts, push back and ask which ones the problem truly depends on.
7. **List open questions with an owner.** Put questions that block design or build first, with a date they are needed by.
8. **Name the risks.** Cover value (will people use it), usability (can they), feasibility (can we build it in the constraints) and viability (cost, support load, legal, brand). Give each a mitigation or a way to learn early.
9. **Fit it on one page.** Cut background history, solution detail and adjectives. Point to detail in the user's own tools rather than pasting it in.
10. **Self-check before handing over.** Every metric has a real or bracketed baseline; there are no invented numbers, quotes or customers; every Must is testable; non-goals exist; someone who missed every meeting could understand the problem.

## Output format

```markdown
# [Feature or problem name]
Owner: [name] | Status: Draft | Last updated: [date] | Reviewers: [names]

## Problem
[Two to four sentences: who has the problem, in what situation, what it costs them or the business.]

## Evidence
- [Source]: [what it shows] (observed / stated / assumed)

## Users
Primary: [role in situation]. Secondary: [...]

## Goals and success metrics
| Goal | Metric | Baseline | Target | How measured |
|------|--------|----------|--------|--------------|
Guardrail: [metric that must not get worse]

## Scope
In scope: [...]
Non-goals: [...]

## Requirements
| # | Requirement (the user can...) | Priority | Notes |
|---|-------------------------------|----------|-------|

## Open questions
| Question | Owner | Needed by |
|----------|-------|-----------|

## Risks
| Risk | Type | Mitigation or how we learn early |
|------|------|----------------------------------|
```

## Example

**Input:** "Customers of our invoicing app keep asking for partial payments. Support says it is the top request. Build it this quarter." The user has no data yet on how many invoices are paid in instalments.

**Output (abridged):**

**Problem:** Small business owners who agree instalment plans with their clients cannot record a partial payment against an invoice. They mark invoices as paid early or track instalments in a separate spreadsheet, so their outstanding balance and automatic reminders are wrong.

**Evidence:** Support tickets tagged "partial payment" last quarter: [count from support] (observed). Support lead says it is the top request (stated; not yet compared with other tags). Owners would move their spreadsheet tracking into the app (assumed).

| Goal | Metric | Baseline | Target | How measured |
|------|--------|----------|--------|--------------|
| Owners record instalments in the app | Share of invoices with more than one payment | [baseline needed] | [target to agree] | Payments data |
| Clients who paid part stop getting wrong reminders | Tickets about incorrect reminders | [baseline needed] | [target to agree] | Support tags |

Guardrail: time to record a full payment does not increase.

**Non-goals:** scheduled automatic instalment charges; partial refunds; changes to tax reports.

| # | Requirement | Priority |
|---|-------------|----------|
| 1 | Owner can record a payment smaller than the invoice total | Must |
| 2 | Invoice shows amount paid and balance remaining | Must |
| 3 | Reminders state the remaining balance, not the original total | Must |
| 4 | Owner can see the payment history of an invoice | Should |
| 5 | Client portal shows the remaining balance | Could |

**Open question:** does the accounting export need one line per payment? (Owner: [finance contact], needed before build.) **Risk:** new reminder wording may confuse clients (usability; test the copy with a few customers before release).

## Limits and safety

- A PRD is an alignment tool. It does not replace user research, data analysis or engineering estimates.
- Never invent baselines, targets, customer counts, quotes, revenue figures or competitor facts. Missing numbers stay bracketed and become open questions.
- Flag requirements that touch personal data, payments, accessibility, health or children, and recommend review by the organisation's legal, privacy or compliance contact. These rules vary by country and sector; do not state them as universal.
- Do not paste confidential roadmaps, unreleased financials, customer names or personal data into an assistant. Anonymise customers, summarise figures, and follow your organisation's policy on AI tools.
