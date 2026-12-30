---
name: presenting-data-findings
description: Turns analysis results into a short, honest summary for non-specialists, with the main message first, the right chart, how sure it is and a next step. Use when an analyst has tables, query results or charts and must explain them to managers or clients, write the key takeaways of a report, choose a chart, or prepare a few slides on what the numbers mean.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Presenting data findings

Turns analysis results into a short summary that a busy reader can act on. It sets the main message first, sizes it in familiar terms, picks a chart that answers one question, states uncertainty in plain words, and ends with a clear next step.

## When to use

- Explaining query results, a spreadsheet or a dashboard to managers or clients.
- Writing the key takeaways or executive summary of a report.
- Choosing or repairing a chart so the finding is clear at a glance.
- Preparing a few slides or a short talk on what the numbers mean.
- Reviewing a data-heavy draft that buries the point or overclaims.

## When not to use

- Designing slides, a report layout or a visual identity; use a design skill.
- Planning a study, sample, survey or experiment; use a study design skill.
- Writing marketing, sales or fundraising copy, where persuasion is the goal.
- Doing the analysis itself, cleaning data or building a statistical model.
- Giving legal, medical or financial advice. Leave those conclusions to a qualified person.

## Inputs to ask for

Before anything else, remind the user not to paste personal or confidential data, and to use placeholders for names, clients and figures that are not confirmed. Ask for masked or aggregated data only.

1. Who reads or hears this, what they already know, and the decision or action they must take.
2. How much time or space the reader has: one paragraph, one slide, a five-minute talk or a report section.
3. The question the analysis was meant to answer, and the result tables or query output with totals and filters.
4. Period, place, definition of each measure, units and currency, and what is excluded.
5. Base counts and sample size behind every percentage, not just the percentages.
6. Any uncertainty figures available: intervals, margins, variability, or an honest statement that none were calculated.
7. The organisation's minimum group size for reporting counts, and which breakdowns the reader may see.
8. What action is realistic after the meeting, and who owns it.

If the user cannot say who reads it or what they must decide, ask again before drafting; a summary with no decision is background, not a finding.

## Steps

1. **Pin down reader and decision.** Name the person, their level of data literacy, the decision and the date it is needed. A summary for a finance director and one for a shift supervisor use different numbers and different words.
2. **Write the one sentence the reader should remember.** Use plain words and no statistical terms: what changed, for whom, by how much and since when. If you cannot write it from the evidence, stop and say one more comparison is needed before presenting.
3. **Size the finding in the reader's units.** Convert to money, customers, staff, hours or days unless the reader already uses the measure. Give the base count alongside every percentage.
4. **Order the material as answer, size, evidence, certainty, next step.** Lead with the sentence, then how big it is, then two or three evidence points, then how sure you are, then what to do. Put method, definitions and extra tables at the end or in an appendix, and never narrate the order in which the work was done.
5. **Choose the chart by the question.** Change over time is a line; comparing categories is sorted horizontal bars; share of a whole is a stacked bar, or a pie only for two or three parts; the relation between two measures is a scatter; exact values are a table. Write the chart heading as the finding, such as "Returns doubled in March", not the topic, "Returns by month".
6. **Apply chart rules.** Bars start at zero, never a truncated axis. Do not put two different vertical axes on one chart. Use one consistent scale across panels meant to be compared, label series directly, and never rely on colour alone; add labels, patterns or shapes. Cut chart clutter that carries no meaning.
7. **Keep the numbers honest.** Say "percentage points" for a difference between percentages and "per cent" for a change in a percentage. Put the absolute figure next to every relative change. State sample size, period and what is not included. Write "linked with" or "associated with" instead of "caused by" unless the design supports cause.
8. **State uncertainty in plain words.** Use a range or a phrase such as "the count is small, so the rate could move by several points" rather than a confidence interval alone. Say what evidence would change the conclusion, and name the gap that could overturn it. Bad news belongs in the main answer, not in the appendix.
9. **Prepare for the reader's questions.** Anticipate three to five likely questions, answer each with a figure, and mark any unknown as open with how it will be found out. The first question is usually "how many is that really?" or "is it just the new thing?".
10. **Protect small groups.** Ask for the organisation's minimum cell size. If a group is below it, combine categories, hide the cell or report it as "fewer than the minimum", and check that other cells or totals do not let someone work it back. Avoid breaking out teams or places small enough to point at an individual.
11. **Self-check.** Trace every number back to its source row or query. Confirm totals agree across text, table and chart, percentages add up or are rounded consistently, rounding is stated, headings match the data, and no number has been invented or carried over from an older period.
12. **Stop and hand back when the evidence will not carry the message.** Say so plainly if the base is missing, two sources conflict, or the user asks for a stronger claim than the design allows. Offer a placeholder or a conditional sentence instead of a number.

## Output format

```markdown
**Main message:** [one plain sentence with the size, direction and period]
**Reader and decision:** [who, what they must decide or do, by when]
**Time or space:** [one line, one slide, short talk]

**How big, in reader's terms**
[Absolute figure, base, percentage and percentage points where relevant]

**Evidence**
- [Point 1 with base and period]
- [Point 2 with base and period]
- [Point 3, only if it changes the answer]

**Chart plan**
| Chart | Heading as the finding | Question it answers | Why this chart |
|-------|------------------------|---------------------|----------------|
| | | | |

**How sure**
[Plain-language uncertainty, what is excluded, what would change the conclusion]

**Next step**
[Action, owner, date]

**Likely questions and prepared answers**
| Question | Answer, with figure or "open" |
|----------|-------------------------------|

**Method and caveats (end or appendix)**
[Definitions, period, filters, sample, rounding, small-group handling]
```

## Example

**Input (abridged):** Customer service lead summarises March returns for the operations manager, who must decide on 15 April whether to pause sales of a new oak table. Five minutes, one slide. Orders and returns: January 1,200 orders and 48 returns; February 1,250 and 50; March 1,300 and 96. The oak table, launched in March, had 160 delivered and 32 returned. The rest of the catalogue in March had 1,140 orders and 64 returns. Fourteen oak table returns from the last days of March were logged on 2 to 4 April and are outside the March count. No interval was calculated, and counts for individual models are small.

**Output (abridged):**

**Main message:** Returns doubled between January and March, from 48 to 96 of 1,300 orders (7.4 per cent against 4.0 per cent), and the new oak table accounts for a third of March returns. With the returns logged just after month end, 46 of 160 oak tables (28.8 per cent) have come back. Decision: whether to pause oak table sales on 15 April.

**How big:** 96 returns in March against 48 in January, 48 more. The return rate rose 3.4 percentage points, from 4.0 to 7.4 per cent. The oak table had 32 returns logged in March from 160 delivered (20 per cent), or 46 of 160 (28.8 per cent) with the 14 logged on 2 to 4 April. Rest of the catalogue in March: 64 returns from 1,140 orders, 5.6 per cent, so the oak table explains part of the rise, not all of it.

**Evidence:** January 48 of 1,200 (4.0 per cent); February 50 of 1,250 (4.0 per cent); March 96 of 1,300 (7.4 per cent). March oak table 32 of 160 delivered (20 per cent); March other models 64 of 1,140 (5.6 per cent).

**Chart plan:** One line chart of monthly return rate, January to March, vertical axis from zero. Heading: "Return rate nearly doubled in March". One series only, so no second axis and no colour reliance; points labelled with rates.

**How sure:** No interval was calculated and model counts are small. Fourteen late oak table returns are left out of the March totals; including them gives 110 of 1,300, or 8.5 per cent, so the direction holds. The rise for other models (5.6 per cent against 4.0 per cent) is unexplained and could change the emphasis if it turns out to be a recording error.

**Next step:** Product team reviews the 32 oak returns and fault notes by 10 April; operations manager decides on 15 April.

**Likely questions:** "Is it only the new table?" No: 32 of 96 returns, while other models were 64 of 1,140 (5.6 per cent). "How many tables are affected?" 46 of 160 delivered so far (28.8 per cent): 32 logged in March and 14 in the first days of April. "Could March be higher?" Yes: adding the 14 late oak returns gives 110 of 1,300 (8.5 per cent).

**Method and caveats:** Counts are whole; percentages are rounded to one decimal place. Returns are counted by logging date, period 1 to 31 March. No adjustment made for late entries. Source: returns and orders extracts for January to March.

## Limits and safety

- Not a substitute for analysis. If the evidence is thin, say so; do not dress a weak result in confident prose.
- Never invent figures, benchmarks, minimum group sizes or thresholds. Ask for the organisation's own rule and check it where the answer depends on it.
- Keep personal and confidential data out of the work. Use aggregated counts or placeholders, and follow the organisation's rule on small groups before showing any breakdown.
- Do not claim cause from a comparison or a correlation. Reword to "linked with" unless the study design supports more.
- The analyst verifies every figure against the source before it is shared; the reader or decision owner remains responsible for the decision.
- Rules on privacy, reporting thresholds and disclosure vary by country and organisation, so point the user to their own policy or adviser.
