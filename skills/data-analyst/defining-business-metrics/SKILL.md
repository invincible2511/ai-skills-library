---
name: defining-business-metrics
description: Defines a business metric or KPI so that everyone counts it the same way, with formula, inclusions, exclusions, time window, source, owner and limits. Use when a team argues over whose number is right, two reports show different figures for the same thing, someone needs KPIs for a dashboard or team, or a term such as active customer, churn or conversion rate has no agreed meaning.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Defining business metrics

Turns an argued-over number into a written definition that two people can compute and get the same result. The output is a definition sheet with formula, inclusions, exclusions, dates, source, owner and limits, plus a note on how any existing reports differ.

## When to use

- Two reports show different figures for the same thing and each side insists its own number is right.
- People use a term such as active customer, churn or conversion rate with different meanings.
- Setting KPIs for a team or dashboard and the decision each one should inform is known.
- Writing or reviewing a metric definition before a target is promised.
- Reconciling a gap between a finance report and an operations report.

## When not to use

- Designing survey questions or analysing survey responses.
- Setting service goals for software, such as uptime or response time targets; another skill covers that.
- Deciding targets for people's pay, bonuses or performance ratings; that belongs to HR and reward.
- Building the dashboard or the query itself. Define the metric here, then build it.
- Explaining why a metric moved. Agree the definition first.

## Inputs to ask for

Before anything else, tell the user not to paste personal or confidential data. Offer placeholders such as [CUSTOMER], [ACCOUNT] and [DATE], and ask for counts and aggregate figures where possible.

1. The decision: who will do what differently when the number goes up or down.
2. The term in dispute, or the metrics the team needs, with the question each answers.
3. Existing definitions and report names, and the reports whose figures disagree.
4. The unit of counting: person, household, account, order, subscription or event.
5. The data source: table, report or system, and the field for the date that counts.
6. Time window, reporting period and time zone.
7. Edge rules already agreed or disputed: tests, staff, refunds, cancellations, duplicate accounts.
8. Who owns the definition and who refreshes the report.
9. Numerator and denominator counts for any ratio, not percentages alone.

## Steps

1. **Start from the decision.** Ask what someone will do differently if the number rises or falls. If nobody would act, say so and do not build it. A metric with no decision behind it becomes a number people defend rather than use.
2. **Keep the set small.** Aim for what a team can act on, often three to five metrics. Write the question each answers in one sentence, and say which ones you dropped and why.
3. **Fix the unit and the group.** Choose the unit of counting (person, account, order or event) before writing the formula. For a proportion such as churn or conversion, the numerator must be part of the denominator's group. For a "per" ratio such as revenue per visitor, both sides must cover the same population and period, and any follow-up window must be stated. Do not count orders from returning customers in the numerator when the denominator is only first-time visitors.
4. **Check ratios with real counts.** Never average percentages of groups of different size. Two stores with 5 orders from 50 visitors (10%) and 10 orders from 500 visitors (2%) average to 6%, but the combined rate is 15 orders from 550 visitors, about 2.7%. Pool the counts instead.
5. **Write the definition sheet.** Record name, plain-language meaning, formula with numerator and denominator, unit of counting, inclusions and exclusions (tests, staff, refunds, cancelled), time window and time zone, which date counts (order, payment or delivery), source table or report, refresh, owner, known limits, version and date.
6. **Decide edge cases with small examples.** Give each rule a worked example and check the arithmetic:
   - Customer leaves and returns: cancels on 5 June and reactivates on 20 June. Event-based churn counts one cancellation; state-based churn says the customer is active at month end and is not churn. Pick one rule.
   - Part refund: an order of 100.00 with 40.00 refunded has a net value of 60.00. Use net for revenue; for active customer, state whether any paid order counts or a positive net amount is required.
   - Order across midnight or month end: placed on 30 June at 23:50 and paid on 1 July at 00:10. Name the date field that counts and the time zone, so both reports place it in the same month.
   - Two accounts for one person: state whether the unit is account or customer. If customer, give the matching rule, such as the same verified email and payment method, and say when duplicates are merged.
7. **Pair every target with a counter-measure.** A target without one can be met by doing harm. A goal to cut average call handling time from 6 to 4 minutes is paired with repeat contacts within 7 days per 100 calls and first-contact resolution. If handling time falls while repeat contacts rise, the gain is not accepted.
8. **Reconcile reports that differ.** List both definitions side by side: unit, numerator, denominator, time window, date field, inclusions and exclusions. Bridge the gap step by step in counts from one number to the other. Only after the bridge is understood, agree one definition, and rename the other report or figure so the two names differ. Do not declare a winner first; find the rule behind each step of the gap.
9. **Control changes.** On any change, issue a new version with a date, record what changed, and either recalculate history under the new rule or show a clear break in the chart. Tell the readers which was done, and keep the earlier version available for reference.
10. **Self-check.** Confirm each metric names a decision, the numerator of every proportion is part of its denominator's group, both sides of every other ratio cover the same population and period, every edge case has a rule with a correct worked example, no percentage is averaged across unequal groups, every target has a counter-measure, and no target, benchmark or statutory definition was invented.

## Output format

```markdown
**Metric:** [NAME] | **Version:** [NUMBER] | **Date:** [DATE] | **Owner:** [ROLE]
**Decision it informs:** [WHO DOES WHAT DIFFERENTLY]

| Field | Definition |
|-------|------------|
| Plain-language meaning | |
| Formula | [NUMERATOR] / [DENOMINATOR] |
| Unit of counting | person / account / order / event |
| Inclusions | |
| Exclusions | tests, staff, refunds, cancelled |
| Time window and time zone | |
| Date that counts | order / payment / delivery |
| Source and refresh | |
| Known limits | |
| Version and date | |

**Edge cases**
| Case | Rule | Small example |
|------|------|---------------|

**Ratio check:** numerator and denominator counts, the pooled rate, and why averaging percentages is not used
**Counter-measures:** each target paired with the measure that would get worse if it were gamed
**Report reconciliation:** definitions side by side, then the bridge in counts from one figure to the other
**Change note:** old version, new version, date, and recalculation or chart break
```

## Example

**Input (abridged):** A coffee subscription club has two June figures. Billing reports monthly churn of 8.0%; Customer analytics reports 6.0%. Both use 200 active customer accounts on 1 June after removing staff and test accounts. Billing counts 16 subscription cancellation events in June. It includes add-on cancellations, customers who cancelled and came back within June, and customers who joined and cancelled within June.

**Output (abridged):**

**Definition:** monthly customer churn is customers active on 1 June with no active subscription on 30 June, divided by customers active on 1 June. Unit: customer account. Excludes staff and test accounts, add-on cancellations, and accounts that joined after 1 June. Date field: subscription status at month end, UTC.

**Bridge from Billing's 16 to 12:**
- Start with 16 cancellation events: 16 divided by 200 equals 8.0%.
- Remove 2 accounts that cancelled and reactivated before 30 June: 16 minus 2 equals 14. They were still active at month end.
- Remove 1 account that joined and cancelled within June: it was not in the 1 June base. 14 minus 1 equals 13.
- Remove 1 add-on cancellation: 13 minus 1 equals 12.
- 12 divided by 200 equals 6.0%, which matches Customer analytics.

The two reports agree once the definition is fixed. Propose 6.0% as monthly customer churn, for both owners to approve, and rename the Billing figure "billing cancellation events" so the names differ.

## Limits and safety

- Not legal, tax, accounting or employment advice. Rules on what may be recorded or reported, and on handling personal data, differ by country and organisation; check with the appropriate owner.
- Do not invent targets, benchmarks, industry averages, statutory definitions or service standards. Mark unknowns as gaps for the owner.
- Do not ask for or accept personal or confidential data. Use placeholders, counts and aggregate figures, and keep identifiers out of the definition sheet.
- A definition is a proposal until the business owner and data owner approve it. Do not announce a new metric or change a published report without their sign-off.
- Pay and performance targets for individuals are out of scope; pass them to HR and reward.
- A definition cannot repair bad source data. If the source is wrong, say so and stop until it is corrected.
