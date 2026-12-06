---
name: synthesising-customer-feedback
description: Clusters raw customer feedback into themes with counts, verbatim quotes, affected segments and severity, separating requests from underlying problems. Use when a product manager, researcher, founder or support lead has a pile of support tickets, interview notes, survey comments, app reviews or sales call notes and wants a feedback synthesis, theme analysis, affinity map or voice of the customer summary, or needs to know what customers actually need rather than what they asked for.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Synthesising customer feedback

Turns a pile of comments into a small number of themes that hold up under questioning. Every count can be traced to the items behind it, every quote is verbatim, and the synthesis says plainly what this data cannot tell you.

## When to use

- A batch of tickets, survey free text, interview notes or reviews needs summarising before planning.
- Stakeholders keep quoting single comments and the team needs the whole picture.
- A monthly or quarterly voice of the customer report is due.
- A list of feature requests needs translating into the problems behind them.

## When not to use

- For rating-scale survey analysis that needs statistics, significance tests or weighting. Use a proper analysis tool.
- For thousands of items pasted at once. Work in batches or a sample, and say which.
- For replying to an individual customer. This is aggregate analysis.
- As proof of how common a problem is across the whole customer base. It describes this sample only.

## Inputs to ask for

1. The feedback items, one per line or row, with an ID for each if possible.
2. Source and collection method for each batch (tickets, interviews, survey question wording, store reviews) and the date range.
3. Segment fields available, such as plan, company size, role, region or tenure. Anonymised.
4. The question the synthesis should answer ("why do trial users not convert", "what to fix in onboarding first").
5. Any existing tag set the team already uses.
6. Context for scale, if known: total customers, survey responses against invitations sent.

## Steps

1. **Check the sample before coding.** Record the sources, date range and item count. Note skews: only complaints, one segment over-represented, one account contributing many items, a survey question that nudged answers. These become caveats at the top.
2. **Split items into observations.** One comment may hold a bug, a request and some praise. Code each observation separately and keep the item ID on each.
3. **Separate the request from the problem.** For each observation, record what the person asked for and, where the text supports it, the problem or goal underneath ("export to spreadsheet" may mean "needs to send figures to their accountant"). Mark the problem as stated or inferred. Do not infer beyond what the words support; leave it blank instead.
4. **Cluster from the bottom up.** Group observations by underlying problem, not by feature. Name each theme in the customer's language as a problem ("Can't tell which invoices are overdue"), never as a solution ("Add filters"). Aim for five to ten themes. Keep an "Other" bucket with its count rather than forcing items to fit.
5. **Count honestly.** Count distinct people or accounts per theme, and say whether a number is people or mentions. Give percentages only of this sample, always with n. Do not compare counts across sources of very different size without saying so.
6. **Pick representative quotes.** One to three verbatim quotes per theme with the item ID. Choose typical quotes, not the most dramatic. Include a contrasting quote where one exists. Never paraphrase inside quotation marks and never write a quote that is not in the data.
7. **Show segments affected.** Break a theme down by segment only where the field exists. Flag groups of only a handful of people as too small to read anything into.
8. **Rate severity with a stated rule.** Define the scale at the top: Blocker (cannot complete a core task, or risk to data, money or security), Major (completes it with a costly workaround), Minor (annoyance). Keep severity separate from frequency; a rare blocker can matter more than a common annoyance.
9. **Say what the data cannot tell you.** Who is silent (churned users, non-users, people who never write in), why people want what they ask for when they did not say, how common a theme is beyond this sample, and whether a fix would change behaviour. Suggest one next research step for each top theme.
10. **Self-check.** Theme counts reconcile with the coded items; every quote matches the source exactly; no theme is named after a solution; no names, emails or account identifiers appear in the output.

## Output format

```markdown
## Summary
[Three to five sentences answering the user's question, with the top themes.]

## Sample and caveats
Sources: [...] | Date range: [...] | Items: [n] | Observations coded: [n]
Caveats: [skews and gaps]

Severity scale: Blocker / Major / Minor, defined as [...]

## Themes
| # | Theme (problem) | People | Mentions | Severity | Segments most affected | Confidence |
|---|-----------------|--------|----------|----------|------------------------|------------|

### 1. [Theme]
Problem: [...] (stated / inferred)
Requests behind it: [the asks people made, with counts]
Quotes: "[verbatim]" (ID) / "[verbatim]" (ID)
Contrasting view: [...]

## Other
[Count and one line on what it contains]

## What this data cannot tell us
- [...]

## Suggested next steps
- [Theme]: [research or data check]
```

## Example

**Input:** 38 free-text answers from a meal-planning app's cancellation survey ("What made you cancel?"), each with plan type (monthly or annual) and tenure. Question: what should we fix first to reduce cancellations?

**Output (abridged):**

**Sample and caveats:** 38 responses, one month, cancellation survey only, so it hears from leavers, not from people who stayed. Monthly plan users are 31 of 38. Several answers mention more than one reason.

| # | Theme (problem) | People | Severity | Segments most affected | Confidence |
|---|-----------------|--------|----------|------------------------|------------|
| 1 | Plans don't fit how the household actually eats | 14 | Major | Monthly, under three months | Medium |
| 2 | Recipes take longer than promised on weeknights | 9 | Major | Mixed | Medium |
| 3 | Charged after trying to cancel | 4 | Blocker | Monthly | High (all describe the same steps) |
| 4 | Too expensive | 8 | Unclear | Mixed | Low |

**Theme 1, requests behind it:** "more vegetarian options" (6), "let me swap meals" (5), "smaller portions" (3). The shared problem is fixed plans that ignore household preferences, not missing recipes. Quote: "Half the week was stuff my kids won't touch" (R12).

**Theme 4 note:** "Too expensive" usually came with no detail. The data cannot separate price from value for money; a short follow-up question would be needed.

**What this data cannot tell us:** whether staying customers share these problems; whether swapping meals would have kept anyone.

**Next step for theme 3:** treat as a possible billing bug, and ask support to check the cancellation flow now rather than waiting for research.

## Limits and safety

- Qualitative feedback shows what problems exist and how people describe them. It does not measure how common they are across all customers.
- Never invent quotes, counts or segments, and never present inferred needs as things customers said.
- Remove names, email addresses, phone numbers, account numbers and any health, financial or other sensitive details before pasting feedback into an assistant. Use item IDs instead. Follow your organisation's policy on customer data and AI tools.
- If feedback reveals a safety issue, a security problem, a possible legal complaint or a customer in distress, route it to the right team immediately rather than waiting for the synthesis.
