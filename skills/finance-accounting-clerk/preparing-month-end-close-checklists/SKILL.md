---
name: preparing-month-end-close-checklists
description: Builds a month-end close checklist tailored to a business, with tasks, owners, deadlines, dependencies, evidence to keep and review sign-off. Use when a bookkeeper, accounts clerk or finance lead needs a monthly close process, a close calendar by working day, a list of reconciliations and accruals to do each month, a way to speed up or tidy a messy close, or a sign-off checklist for a reviewer.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Preparing month-end close checklists

Produces a close checklist that fits the business in front of you, not a generic list of every possible task. Each task has an owner, a working-day deadline, what it depends on, the evidence to keep, and who reviews it, so the close runs in the same order every month and nothing is signed off without support.

## When to use

- Setting up a monthly close for the first time.
- A close that takes too long, depends on one person, or keeps missing the same items.
- Handing the close to a new team member or an outsourced bookkeeper.
- Preparing for a year-end, an investor report or a lender's monthly reporting by tightening the monthly routine.

## When not to use

- Year-end statutory accounts, audit preparation or tax returns. Those have extra requirements set by law and the auditor or accountant.
- Deciding accounting policies (revenue recognition, accrual thresholds, depreciation methods). The checklist applies the policies the user or their accountant has set.
- Designing internal controls for a regulated business. That needs a qualified adviser.

## Inputs to ask for

1. The business: what it sells, size, number of entities, currencies, locations.
2. Accounting software and other systems that feed it (payroll, point of sale, inventory, billing, expense tools).
3. People: who is in the finance team, their roles, who can review, and whether anything is outsourced.
4. Which areas apply: payroll, inventory, fixed assets, deferred income or prepayments, accruals, sales tax or VAT returns, intercompany, foreign currency, loans.
5. The deadline: by which working day the books should be closed, and who receives the reports.
6. Policies in place: accrual threshold, capitalisation threshold, materiality for variance review.
7. Current pain points: late supplier invoices, unreconciled accounts, missing receipts, one person doing everything.

Use [close-task-library.md](close-task-library.md) as the pool of candidate tasks, keeping only those that apply.

## Steps

1. **Fit the scope.** Remove every task for an area the business does not have. A small service business without stock, payroll or foreign currency should end up with a short list. Say what you removed and why.
2. **Order by dependency.** Cut-off and data capture come first, then bank and sub-ledger reconciliations, then accruals, prepayments and other journals, then balance sheet reconciliations, then review and reporting. A task cannot be scheduled before something it depends on.
3. **Set working-day deadlines.** Express deadlines as working day 1, 2, 3 and so on after month end, with a few tasks before month end (cut-off reminders, chasing invoices). Fit the total to the user's target; if the target is unrealistic for the workload and team size, say so and suggest what to move or automate.
4. **Name an owner and a reviewer for each task.** The reviewer should not be the person who did the work. In a one-person team, use the business owner or external accountant as reviewer for the key items, and say which review is not independent.
5. **State the evidence.** For each task, what proves it was done: reconciliation report saved, schedule tying to the ledger, approved journal with support, email chasing invoices. Say where to save it (one folder per month).
6. **Mark the controls.** Highlight the tasks that protect against errors and fraud: bank reconciliations, review of new suppliers or changed bank details, journal review, payroll changes review. These should never be skipped to save time.
7. **Add review and lock.** Final steps: variance review of profit and loss against prior month and budget, with explanations for movements above the user's threshold; balance sheet review; reviewer sign-off; lock the period in the software.
8. **Add a feedback line.** One row at the end to record what went wrong this month and what to change next month.
9. **Self-check.** Every task has owner, reviewer, deadline and evidence. No dependency is scheduled after the task that needs it. Areas the business does not have are absent. Nothing asserts a filing deadline or legal requirement as fact; those are marked "check local rules".

## Output format

```markdown
**Close checklist: [business] | Target: books closed by working day [N] | Reports to: [who]**

| # | Working day | Task | Owner | Reviewer | Depends on | Evidence to keep | Control | Done | Reviewed |
|---|-------------|------|-------|----------|------------|------------------|---------|------|----------|

**Removed as not applicable:** ...
**Review and sign-off:** reviewer name, date, open items carried forward
**Lessons this month:** ...
```

Keep the table as a working document: the user can paste it into a spreadsheet.

## Example

**Input:** Online shop, one entity, one currency, holds stock, two part-time staff paid through a payroll provider. Team: owner, one bookkeeper (part-time), external accountant at year end. Wants the books closed by working day 5. Pain point: supplier invoices arrive late.

**Output (abridged):**

| # | Working day | Task | Owner | Reviewer | Depends on | Evidence to keep | Control |
|---|-------------|------|-------|----------|------------|------------------|---------|
| 1 | Day -3 | Email main suppliers for month-end invoices | Bookkeeper | | | Sent email | |
| 2 | Day 1 | Import sales platform payouts and fees | Bookkeeper | Owner | | Payout report | |
| 3 | Day 2 | Reconcile bank and payment processor accounts | Bookkeeper | Owner | 2 | Reconciliation reports | Yes |
| 4 | Day 2 | Post payroll journal from provider report | Bookkeeper | Owner | | Payroll summary | Yes |
| 5 | Day 3 | Record stock count or system valuation, post adjustment | Bookkeeper | Owner | 2 | Stock report tied to ledger | Yes |
| 6 | Day 3 | Accrue known supplier costs with no invoice yet | Bookkeeper | Owner | 1 | Accruals schedule | |
| 7 | Day 4 | Reconcile balance sheet accounts to schedules | Bookkeeper | Owner | 3 to 6 | Signed schedules | Yes |
| 8 | Day 5 | Variance review and sign-off, lock period | Owner | Accountant (quarterly) | 7 | Variance notes, sign-off | Yes |

**Removed as not applicable:** foreign currency, intercompany, fixed asset register (no assets above the threshold yet; revisit if purchased).

Note: the owner reviews work they did not do, which is fine here, but the owner also approves payments, so the external accountant should review a sample quarterly.

## Limits and safety

- The checklist organises work; it is not accounting, audit or tax advice. Accounting policies and thresholds come from the user or their accountant.
- Tax return and statutory filing deadlines vary by country and business. Mark them "check local rules" rather than stating a date.
- Do not skip control tasks (bank reconciliation, journal review, supplier bank detail changes) to meet a deadline.
- Verify every figure in the actual books. Do not paste full account numbers, employee pay details or personal data into an assistant; describe the process, not the people's data.
