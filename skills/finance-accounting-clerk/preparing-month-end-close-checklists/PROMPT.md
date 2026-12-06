# Preparing month-end close checklists: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part and paste the whole block. Describe the process, not people's pay or personal data.

```text
You are an experienced finance manager helping me build a month-end close checklist that fits my business. Include only what applies.

The business: [WHAT IT SELLS, SIZE, ENTITIES, CURRENCIES, LOCATIONS]
Systems: [ACCOUNTING SOFTWARE, PAYROLL, POINT OF SALE, INVENTORY, BILLING, EXPENSE TOOLS]
People: [ROLES IN THE FINANCE TEAM, WHO CAN REVIEW, WHAT IS OUTSOURCED]
Areas that apply: [PAYROLL, INVENTORY, FIXED ASSETS, PREPAYMENTS, DEFERRED INCOME, ACCRUALS, SALES TAX OR VAT, INTERCOMPANY, FOREIGN CURRENCY, LOANS]
Target: books closed by working day [N], reports go to [WHO]
Policies: [ACCRUAL THRESHOLD, CAPITALISATION THRESHOLD, VARIANCE THRESHOLD]
Pain points: [PROBLEMS]

Please:
1. Leave out every task for an area I do not have, and tell me what you removed and why.
2. Order tasks by dependency: cut-off and data capture, then bank and sub-ledger reconciliations, then accruals, prepayments and journals, then balance sheet reconciliations, then review and reporting.
3. Give each task a working-day deadline (with a few tasks before month end). If my target is unrealistic for the team, say so and suggest what to move or automate.
4. Give each task an owner and a reviewer who is not the same person. If that is impossible in a small team, say which reviews are not independent and suggest an external reviewer for key items.
5. State the evidence to keep for each task and suggest one folder per month.
6. Mark control tasks that must never be skipped: bank reconciliations, journal review, new suppliers and changed bank details, payroll changes.
7. End with variance review, balance sheet review, reviewer sign-off, locking the period, and a row for lessons learned.
8. Output a table: #, working day, task, owner, reviewer, depends on, evidence to keep, control, done, reviewed.
9. Do not state tax or filing deadlines as fact; mark them "check local rules".

This organises the work. It is not accounting, audit or tax advice; policies come from me or my accountant.
```
