---
name: investigating-metric-changes
description: Finds out why a number went up or down by checking the data first, then splitting the change by segment and time, and testing possible causes. Use when sales, sign-ups, traffic, conversion, costs or another figure suddenly dropped or jumped, a manager asks what happened to this week's numbers, or an analyst must explain a spike or dip in a dashboard.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Investigating metric changes

Finds out why a number moved by checking whether the change is real, measuring how unusual it is, splitting it by segment and time, and testing candidate causes. The answer leads with the short conclusion, the size, the location and the confidence, not with a pile of charts.

## When to use

- A dashboard figure, report or weekly total has dropped or jumped and someone asks why.
- A manager asks what happened to this week's sales, sign-ups, traffic, conversion or costs.
- An analyst needs to explain a spike or dip before a meeting or decision.
- A change looks large to the eye but nobody has checked whether it sits outside normal movement.

## When not to use

- Diagnosing software errors, broken jobs or stack traces; hand those to an engineering investigation.
- Writing an incident postmortem after a serious failure; that is a separate process.
- Forecasting or planning future numbers from a past trend.
- Judging whether a campaign was worthwhile or setting prices; this skill explains a movement, it does not choose strategy.

## Inputs to ask for

Remind the user first not to paste personal or confidential data. Ask for segment totals and aggregated figures, remove names, emails, customer identifiers and order references, and use placeholders such as [SEGMENT], [REGION] and [DATE RANGE]. If the work needs row-level data, suggest it stays in an approved tool and share only the summary.

1. The metric, its exact definition and the table or dashboard it comes from.
2. This period's value and the periods to compare: the previous period, a normal range of recent periods, and the same period last year if available.
3. When the data was loaded or last refreshed, the period close and the time zone used for day and week boundaries.
4. A breakdown by useful segments such as channel, product, region, device, customer type or new versus returning.
5. The parts of the metric if it is a ratio or a product, for example visitors, conversion rate and average order value.
6. A log of known internal changes in the period: releases, price changes, campaigns starting or ending, stock outs, form or payment issues, staffing or opening hours.
7. What decision depends on the answer, the threshold for a change worth explaining, and who owns the metric.

## Steps

1. **Ask what decision the answer will change.** That decides how deep to go and when to stop. People often ask why sales fell when they mean orders, revenue or margin, and the answer differs. Confirm the definition before pulling numbers.
2. **Check the change is real before explaining it.** In order, check late or missing data and whether the last period is complete; duplicate loads, shown by row counts jumping or the same segment repeating; a tracking or definition change such as a renamed event, changed filter or altered refund rule; time zone boundaries; a different number of working days; and holidays. Ask when the data was refreshed and when the period closes. If one of these explains the move, fix it, report the corrected figure and stop.
3. **Judge whether the change is unusual.** Compare with normal week-to-week movement over many recent periods, not only with the previous point, and with the same period last year where seasonality applies. State the usual range. A fall that looks sharp beside last week can sit inside normal variation. Check whether one day or one working day shifted the period. Check also that the base is not tiny: a jump from 4 to 9 may be nothing but chance, so report counts and rates together.
4. **Split the change, not the level.** For each segment compute this period minus the comparison period in absolute units, sort by contribution and confirm the contributions add to the total change. This works for counts and sums. For a rate or an average, split the numerator and the denominator separately, or weight each segment by its share and show the mix effect (step 6). For unique counts, segments can overlap, so say so. Do not chase a segment because it is large in level, or because a small segment moved a large percentage. Look for concentration: one segment usually carries most of the change, while a broad move points to a common cause. Break down one level at a time so the pieces still sum to the total.
5. **Break the metric into its parts.** For a multiplicative figure such as revenue = visitors x conversion rate x average order value, change one factor at a time while holding the others at their comparison values, and confirm the pieces sum to the total change. The size of each piece depends a little on the order in which the factors are changed, so state the order. Say which part moved and whether it is the numerator or denominator. A rate can move because its own behaviour changed or because the mix changed.
6. **Check for a mix effect.** A total rate can fall while every segment's rate stays the same or rises, if traffic shifts towards a lower-rate segment. Recompute the total using last period's segment shares; if the fall disappears, mix explains it. For example, last week segment A had 5,000 visits at 10 per cent conversion (500 orders) and segment B had 5,000 at 2 per cent (100 orders), so the total was 600 of 10,000, or 6.0 per cent. This week A had 2,000 visits at 11 per cent (220 orders) and B had 8,000 at 2 per cent (160 orders), so 380 of 10,000, or 3.8 per cent. Both segment rates held or rose, yet the total fell.
7. **List candidate causes before hunting for evidence.** For each one write what it predicts: when it would start, who is affected and who is not. Include external causes such as a holiday, competitor action, season or supply change, and internal ones such as a release, price change, a campaign ending, a stock out, a broken form or payment step, or a store or staffing change. Then look for evidence that rules each out. Timing alone is not proof: a drop starting on the same day as a release can also match a supplier delay. Look for a comparison group that should be untouched, such as another region, app against web, or existing against new customers, and check whether the granular pattern fits the prediction.
8. **Say how sure you are.** Use four levels: confirmed (seen in source data, logs or a control), likely (evidence matches the prediction and other candidates are ruled out), possible (consistent but not yet tested), and ruled out (contradicted by the data). "We do not know yet" followed by the next check is a valid answer and better than a guess. Do not treat timing alone as confirmation.
9. **Stop at the right point.** Stop when the explained segments cover most of the change, using the threshold agreed with the user, or when the next check would not change the decision or the owner. A small unexplained tail can stay recorded. If the remaining work is a software fault, a serious incident or a forecast, hand it over.
10. **Hand off clearly.** Finish with the conclusion, the short answer first, then the size, where it moved, the likely reason with its confidence, what was ruled out, the next check and its owner. Self-check: the contributions add to the total change, size and rate use the same period, every confidence claim matches the evidence, and no figure was invented.

## Output format

```markdown
**Short answer:** [one or two sentences: what moved, by how much, and the main reason or that it is not yet known]
**Size:** [from X to Y, change in units and per cent], against a usual range of [range] and same period last year [change]
**Real and unusual:** [yes or no, with the check that settled it]
**Where it moved:**
| Segment | Last period | This period | Change | Share of change |
|---------|-------------|-------------|--------|-----------------|
**Why:** [cause] with confidence [confirmed, likely, possible, or not yet known] because [evidence]. [Breakdown by metric part if useful.]
**Ruled out:** [candidate and the evidence that ruled it out]
**Next step and owner:** [check, owner, by when]
```

## Example

**Input (abridged):** Online shop, weekly revenue. Week 18 to 24 May against week 11 to 17 May, same number of working days, no public holiday. Data loaded Tuesday; period closed and complete. Revenue 120,000 then 99,000. The previous eight weeks moved between -4 per cent and +3 per cent week to week; the same week last year was down 2 per cent. Parts: 100,000 visits, 3.00 per cent conversion and average order value 40. Known change: a paid campaign ended on the Monday. Web and app orders ship from the shop's own warehouse; marketplace orders use marketplace stock.

**Output (abridged):**

Short answer: weekly revenue fell by 21,000 (17.5 per cent). The marketplace channel lost 8,000 to a stock out; a paid campaign that ended is the likely cause of most of the lost visits; part of the fall in conversion is not yet explained.

Real: no duplicate load, no gap in tracking events, definition unchanged, time zone consistent. Unusual: down 21,000, or 17.5 per cent, outside the normal weekly range.

| Segment | Last period | This period | Change | Share of change |
|---------|-------------|-------------|--------|-----------------|
| Web | 70,000 | 60,000 | -10,000 | 48 per cent |
| App | 30,000 | 27,000 | -3,000 | 14 per cent |
| Marketplace | 20,000 | 12,000 | -8,000 | 38 per cent |
| Total | 120,000 | 99,000 | -21,000 | 100 per cent |

Parts of revenue: visits fell from 100,000 to 90,000 (worth -12,000 at the old conversion and order value), conversion fell from 3.00 to 2.75 per cent (-9,000), average order value stayed at 40 (0). These add to -21,000. This is a second view of the same 21,000 as the table, so the two must not be added together.

Why: marketplace lost 8,000, confirmed as a stock out of the top three lines from Tuesday to Friday in the marketplace stock list. Paid visits fell by 9,000 of the 10,000 drop in visits, likely the campaign ending on Monday, to confirm with the campaign log. The stock out probably explains part of the 9,000 conversion loss too, since those visitors could not buy. Next check: conversion by channel, to see how much of the fall is left on web, owned by the analytics engineer.

Ruled out: public holiday and extra working day (same working days, no holiday); duplicate load and tracking gap (row counts and event counts steady); a release causing the conversion dip (app conversion was flat and web fell across the week, not from a deploy point).

## Limits and safety

- Remind the user not to paste personal or confidential data. Work from segment totals and use placeholders; keep row-level extracts in approved tools.
- Never invent a cause, a figure or a benchmark. If the data is missing or the evidence is thin, say what is not yet known and name the next check.
- Timing alone is not proof. Check a comparison group or a source log before calling a cause confirmed.
- This skill explains an observed change. It does not forecast future values, judge strategy, or replace an incident postmortem for a serious failure. Software faults and stack traces belong to an engineering investigation.
- How much change matters differs by team; use the user's threshold and context rather than a fixed cut-off.
