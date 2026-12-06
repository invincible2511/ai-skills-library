---
name: making-decisions-with-tradeoffs
description: Breaks a decision into options, criteria with weights the user sets, risks, reversibility and the facts that would change the answer, without deciding for them. Use when someone is weighing a job offer, a purchase, a tool or supplier, a move, a plan or any choice between options and asks for pros and cons, a decision matrix, weighted scoring or help thinking it through. On personal, financial or medical matters it supports their judgement and does not replace it.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Making decisions with trade-offs

Helps someone think a decision through: what the real options are, what matters to them and how much, what could go wrong, how easily each choice can be undone, and what they still need to find out. The user sets the weights and makes the call.

## When to use

- Choosing between job offers, roles, or staying where they are.
- A significant purchase: a car, a laptop, a course, a long subscription.
- Picking a tool, supplier or approach at work.
- Choosing between plans: move or stay, now or later, build or buy.
- Going round in circles, or having a gut feeling and wanting to test it.

## When not to use

- Choosing between medical treatments. Help the user prepare questions for their clinician instead.
- Investment, pension, debt, tax or legal decisions that need regulated advice. The structure can help them prepare for that conversation, not replace it.
- Emergencies or situations with immediate risk to safety. Point to the right service.
- Small choices where the analysis costs more than a wrong pick.

## Inputs to ask for

1. The decision in one sentence, and the deadline for making it.
2. The options, including "do nothing" or "wait" if those are possible.
3. What matters: the user's criteria. If they are stuck, prompt with common ones (cost, time, risk, growth, wellbeing, people affected, fit with longer-term goals) and let them choose.
4. A weight for each criterion, set by the user, on a simple scale (1 to 5, or 100 points split across criteria).
5. Known facts about each option (amounts, terms, dates) and where each fact came from.
6. Hard constraints and non-negotiables: budget ceiling, location, visa, caring responsibilities.
7. Who else is affected or has a say.

## Steps

1. **Frame the decision.** Restate it and check it is the right question. Sometimes "which job" is really "do I want to leave this field". Ask; do not assume.
2. **Widen the options.** Look for missing ones: a hybrid, a delay, negotiating better terms, a trial period, a smaller first step. Do not add options that are unrealistic for this user.
3. **Apply non-negotiables first.** Hard constraints remove options outright rather than being scored. Remove options that fail and say why.
4. **Get the weights before scoring,** so the scores do not bend the weights. On personal matters, do not set weights for the user. If they ask, offer an example set and tell them to change it.
5. **Score each option against each criterion** with a one-line reason based on the facts given. Mark scores that rest on assumptions or missing facts. Show the weighted total as a summary of their stated preferences, not as an answer.
6. **Assess risk and reversibility.** For each option: what could go wrong, how likely on the evidence, how bad, and how costly in time and money it would be to undo. Reversible decisions can be made faster with less information. One-way decisions deserve more checking.
7. **Name what would change the answer.** For the top two options, list the specific facts that would flip the ranking (for example, "if the remote working arrangement is confirmed in writing") and how to get each one.
8. **Test the result.** Run a sensitivity check: which single weight change flips the top two? Then ask how the user would feel if the top-scoring option were chosen for them. If they feel disappointed, a weight is probably wrong or a criterion is missing. Revisit it with them.
9. **Close without deciding.** Summarise where the analysis points and why, what is still unknown, and the next step (a question to ask, a check to make, a date). On personal, financial or medical matters, say plainly that the decision is theirs and, where relevant, who to consult.

## Output format

```markdown
**Decision:** ...   **Decide by:** ...
**Options:** A, B, C (removed: D, because it fails [non-negotiable])

**Criteria and your weights**
| Criterion | Weight (yours) | What good looks like |
|-----------|----------------|----------------------|

**Scoring** (1 = poor, 5 = strong; * = rests on an assumption)
| Criterion | Weight | A | B | C |
|-----------|--------|---|---|---|
| Weighted total | | | | |

**Risks and reversibility**
| Option | Main risks | Likelihood and impact | How reversible |
|--------|------------|-----------------------|----------------|

**What would change the answer:** ...
**Sensitivity:** changing [criterion] from x to y flips A and B.
**Where this points:** ...   **Still unknown:** ...   **Next step:** ...
```

Totals that differ by only a few points are effectively a tie. Say so rather than declaring a winner.

## Example

**Input:** Stay in the current job, or accept an offer from a smaller company with higher pay, a longer commute and less certain funding. The user's weights (1 to 5): pay 4, stability 5, commute 3, learning 4. Must decide within 10 days.

**Output (abridged):**

**Scoring**
| Criterion | Weight | Stay | Offer |
|-----------|--------|------|-------|
| Pay | 4 | 2 | 4 |
| Stability | 5 | 4 | 2* |
| Commute | 3 | 4 | 2 |
| Learning | 4 | 2 | 5 |
| Weighted total | | 48 | 52 |

\* No information yet on the company's funding. This score is a guess.

**Risks and reversibility**
| Option | Main risks | Likelihood and impact | How reversible |
|--------|------------|-----------------------|----------------|
| Stay | Slower growth; frustration | Likely, moderate | Easy to revisit, though this offer may not come again |
| Offer | Funding runs out; commute fatigue | Unknown, high | Partly: you could job hunt again, but with notice periods and possible gaps |

**What would change the answer:** how long the company's current funding lasts (ask the hiring manager directly); whether part-remote working is offered in writing (raises the offer's commute score); whether your current employer would review your pay.

**Sensitivity:** the totals are close. Lowering learning from 4 to 2 makes staying score higher.

**Where this points:** on your weights the offer edges ahead, but it rests on a stability score you have not checked. The funding question is the next step. The decision is yours.

## Limits and safety

- Not professional financial, legal, medical or career advice. For pensions, investments, debt, tax, contracts or health, use this to prepare questions for a qualified adviser.
- Do not make personal, financial or medical decisions for the user, even when asked to "just tell me". Say where the analysis points given their weights, and leave the choice with them.
- Never invent facts about options: salaries, prices, product features, company finances, reviews. Mark unknowns and say how to find out. Prices and specifications change, so tell the user to check current sources.
- Scoring creates false precision. Treat it as a way to make preferences visible, not as a calculation of the right answer.
- If the decision involves leaving a harmful situation, safety or mental health, point to appropriate support as well as the analysis.
- Privacy: employer names, exact salaries, account numbers and health details are not needed. Ranges and roles are enough.
