---
name: prioritising-the-backlog
description: Scores backlog items with RICE or value versus effort, records confidence and assumptions, and produces a ranked list with a cut line and items to decline. Use when a product manager, team lead or founder has a list of feature requests, bugs, ideas or epics and needs to prioritise a backlog, pick what goes into the next quarter or sprint, run a RICE scoring session, build a value effort matrix, or explain to stakeholders why something is not being done.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Prioritising the backlog

Scores a list of candidate items with one transparent framework, so the ranking can be argued with on its inputs rather than on opinion. The output shows the assumptions behind each score, which assumptions would change the order, and a clear list of what the team is saying no to and why.

## When to use

- Planning a quarter, cycle or sprint and there is more on the list than the team can do.
- Stakeholders disagree about what comes next and need a shared, visible method.
- A backlog has grown stale and needs ranking and pruning.
- Someone needs a reasoned "not now" for a request.

## When not to use

- When there is no agreed goal for the period. Agree the goal first; scoring without one only formalises preference.
- For work that is mandatory regardless of score, such as legal obligations, security fixes or contractual commitments. List these separately as committed.
- For detailed sprint planning, estimation or capacity modelling. This sets the order, not the schedule.
- As a substitute for judgement. A score is an input to a decision, not the decision.

## Inputs to ask for

1. The goal or objective for the period that items will be scored against.
2. The candidate items, one line each, with a short description.
3. Which framework the user wants: RICE, or value versus effort. If they are unsure, recommend one (see step 2).
4. For RICE: reach per item for a fixed time period, from their data where possible.
5. Effort estimates from the people who will do the work, in one unit (person-weeks is common).
6. Team capacity for the period in the same unit.
7. Known dependencies, deadlines and committed work.
8. Evidence behind each item: research, data, customer requests, or none.

## Steps

1. **Anchor on the goal.** Restate the goal in one line. Every value or impact score is relative to that goal, not to general usefulness. If the user has no goal, stop and help them write one before scoring.
2. **Help the user choose the framework.** Recommend RICE when reach can be estimated from real data and the items are similar in kind. Recommend value versus effort when data is thin, the items are very different, or time is short. Use one framework for the whole list. Let the user decide.
3. **Clean the list.** One outcome per item. Split items too large to estimate, merge duplicates, and move committed work into its own lane with its effort, because it reduces capacity even though it is not ranked.
4. **Fix the scales before scoring.** Use the scales in [scoring-scales.md](scoring-scales.md) and state the units at the top (reach per quarter, effort in person-weeks). Every item uses the same scales.
5. **Score from the user's inputs.** Reach and effort come from the user's data and the team's estimates. If they are missing, ask. If the user wants a first pass anyway, label the figure as a placeholder, set confidence to low, and never present it as data. For RICE, count reach only among people the goal applies to.
6. **Make confidence explicit.** For each item record the confidence level, the main assumption behind the score, and the evidence for it. Low-confidence items with high potential are candidates for a cheap test, not for the top of the list.
7. **Rank, then sanity-check.** Calculate, sort and show the arithmetic. Then look at the top of the list against the goal, dependencies and capacity. If the ranking contradicts the user's judgement, find which input causes it and discuss that input, rather than quietly overriding the score. Break ties in favour of lower effort, then higher confidence.
8. **Show what moves the ranking.** For the top items and those near the cut line, name the single assumption that would change their position ("if reach is half this, it drops below item C").
9. **Draw the cut line and say no.** Fill capacity from the top after committed work. For each item below the line give a reason (off-goal, low reach, low confidence, high effort for the value, duplicate) and what would change the answer. Draft one sentence the user can send to the requester.
10. **Self-check.** Recalculate every score, confirm the scales were applied consistently, confirm nothing estimated is presented as data, and confirm committed work sits outside the ranking.

## Output format

```markdown
**Goal:** ...
**Framework and scales:** RICE (reach per [period], impact scale, confidence levels, effort in [unit])
**Capacity:** [n] | **Committed (not ranked):** [item, effort, why]

| Rank | Item | Reach | Impact | Confidence | Effort | Score | Main assumption | Evidence |
|------|------|-------|--------|------------|--------|-------|-----------------|----------|
------ cut line ([n] of [n] capacity used) ------

**What moves the ranking:** ...

**Saying no (for now):**
| Item | Reason | What would change the answer | Message to requester |
|------|--------|------------------------------|----------------------|

**Assumptions to test first:** ...
```

For value versus effort, replace the score columns with Value (1 to 5), Effort (1 to 5) and Quadrant.

## Example

**Input:** Goal: reduce cancellations in a customer's first 30 days. About 800 new accounts a quarter. Capacity 6 person-weeks, with 1 committed to a security fix. RICE chosen. Team estimates for reach and effort supplied by the user.

**Output (abridged):**

**Capacity:** 6 person-weeks; 1 committed (login rate limiting fix), so 5 to rank against.

| Rank | Item | Reach | Impact | Conf. | Effort | Score | Main assumption |
|------|------|-------|--------|-------|--------|-------|-----------------|
| 1 | Guided setup checklist | 800 | 2 | 80% | 3 | 427 | Early cancellers drop out during setup (seen in funnel data) |
| 2 | Rewrite welcome emails | 800 | 1 | 50% | 1 | 400 | Emails are read; no open-rate data yet |
| 3 | Bulk import from spreadsheet | 300 | 3 | 50% | 4 | 113 | Importers cancel because manual entry is slow (two interviews) |
| 4 | Dark mode | 800 | 0.25 | 80% | 2 | 80 | Little link to early cancellations |
| 5 | Single sign-on | 20 | 2 | 80% | 6 | 5 | Only enterprise trials need it |

Cut line after rank 2: 4 of 5 person-weeks used.

**What moves the ranking:** If welcome email data raises confidence to 80%, item 2 scores 640 and goes first. Item 3 needs its impact confirmed; even at 80% confidence it scores 180 and stays third, so test it before building.

**Saying no:** Single sign-on, reach in the goal group is very small; revisit if an enterprise goal is set. Message: "We're focused on first-month cancellations this quarter, and single sign-on affects very few new accounts, so it's not in this plan. We'll look again if enterprise becomes a focus."

## Limits and safety

- Scores are only as good as their inputs. Treat them as a structured conversation, not an objective truth.
- Never invent reach, effort, revenue or customer counts. Placeholders must be labelled and carry low confidence.
- Do not rank legal, regulatory, security or safety obligations against discretionary work. Requirements vary by country and sector; check with the relevant team rather than assuming.
- Do not paste confidential revenue figures, customer names or personal data into an assistant. Use anonymised or rounded figures, and follow your organisation's policy on AI tools.
