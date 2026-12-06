---
name: reconciling-bank-accounts
description: Guides a bank reconciliation by matching the ledger to the bank statement, listing timing differences and unmatched items, and proposing adjustments. Use when a bookkeeper or accounts clerk needs to reconcile a bank or credit card account, find why the ledger and statement balances do not agree, trace an unexplained difference, spot duplicates, transposition errors or missed bank fees, or prepare a reconciliation statement for review.
license: CC-BY-4.0
metadata:
  author: Ajinkya Pawar
  version: "1.0"
---

# Reconciling bank accounts

Walks through a bank reconciliation the way an experienced bookkeeper would: start from agreed balances, match what can be matched, explain every remaining item, and find the cause of any difference. Adjustments are proposed for approval, never posted on the assistant's say-so.

## When to use

- Month-end or period-end reconciliation of a bank, savings or credit card account.
- The ledger balance and statement balance do not agree and the difference cannot be found.
- Catching up several months of unreconciled transactions.
- Preparing a reconciliation statement and support for a reviewer.

## When not to use

- Investigating suspected fraud or theft. Stop and report to the business owner or the appropriate person; preserve the records.
- Deciding the accounting or tax treatment of an unusual item. Flag it for the accountant.
- Reconciling accounts other than cash (receivables control, payroll liabilities). The method is similar but the sources differ.

## Inputs to ask for

Ask the user to mask account numbers and remove personal details of individuals before pasting.

1. Account and period: which account, statement end date.
2. Statement closing balance at that date, and the opening balance.
3. Ledger (cash book) balance at the same date.
4. Ledger transactions for the period: date, reference, description, amount.
5. Statement lines for the period: date, description, amount.
6. Outstanding items from the previous reconciliation, if there was one.
7. The sign convention used in each list.

## Steps

1. **Confirm the starting point.** The previous reconciliation must have balanced. Check that its outstanding items are either cleared this period or still listed. If the opening balances do not agree with the last reconciliation, fix that first; a difference carried forward will never be found in this month's items.
2. **Normalise the data.** Same sign convention in both lists, amounts rounded to two decimal places, dates in one format.
3. **Match in passes, tightest first.**
   - Pass 1: same amount and same reference or description.
   - Pass 2: same amount within a short date window (a few days for cheques and transfers, longer for cheques that clear slowly).
   - Pass 3: one-to-many, such as several receipts banked as one deposit, or a batch payment covering several bills.
   Record the basis of each match.
4. **Classify what is left.**
   - In the ledger, not the bank: outstanding payments and cheques, deposits in transit. Normal if recent; investigate if old.
   - In the bank, not the ledger: bank fees, interest, direct debits, standing orders, card fees, payments received that were not recorded. These need entries in the ledger.
   - In both but different: amount differences, which point to errors.
5. **Look for the cause of any remaining difference.** Calculate the unexplained difference and test it:
   - Equals a single item: that item is missing from one side, or duplicated on the other.
   - Divisible by 9: likely a transposition (54.00 entered as 45.00) or a misplaced decimal point (120.00 entered as 12.00).
   - Half the difference equals an item: that item was probably entered with the wrong sign, as money in instead of money out or the reverse.
   - Round amount: a missed fee, a bank charge or a typing error in one digit.
   Check duplicates in the ledger (same amount, payee and date range) and stale items carried over from earlier months.
6. **Build the reconciliation statement.** Both sides must reach the same adjusted balance:
   - Bank: statement balance, plus deposits in transit, minus outstanding payments, equals adjusted bank balance.
   - Ledger: ledger balance, plus bank receipts not yet recorded, minus bank charges and payments not yet recorded, plus or minus errors found, equals adjusted ledger balance.
7. **Propose adjustments for approval.** One line per proposed entry: date, accounts, amount, reason, evidence. Corrections of ledger errors are shown separately from new entries for bank-only items.
8. **Flag items needing attention.** Outstanding items older than the user's threshold (ask what it is), unexplained receipts, payments to unfamiliar payees, and anything that looks irregular.
9. **Self-check.** Adjusted balances agree, every unmatched item has a classification, and proposed entries would, once posted, make the ledger equal the adjusted figure.

## Output format

```markdown
**Account:** [masked] | **Period end:** [date] | **Status:** reconciled / difference of [amount] remaining

**Reconciliation statement**
| Bank side | Amount | Ledger side | Amount |
|-----------|--------|-------------|--------|
| Statement balance | | Ledger balance | |
| Add deposits in transit | | Add receipts not recorded | |
| Less outstanding payments | | Less fees and payments not recorded | |
| | | Errors (+/-) | |
| Adjusted bank balance | | Adjusted ledger balance | |

**Unmatched items:** date, description, amount, side, classification, likely cause
**Proposed adjustments (for approval):** date, debit, credit, amount, reason, evidence
**Follow up:** stale items, queries, anything irregular
```

## Example

**Input:** Business current account, 31 March. Statement balance 12,480.00. Ledger balance 11,882.00. Previous reconciliation balanced. After matching, unmatched: ledger cheque 0412 for 350.00 dated 29 March not on statement; statement monthly fee 22.00 not in ledger; statement receipt 1,850.00 from a customer, ledger shows 1,580.00 for the same invoice on the same date.

**Output (abridged):**

Ledger versus statement for the customer receipt: 1,850.00 minus 1,580.00 equals 270.00, which divides by 9 exactly (30), consistent with the 8 and 5 being swapped when the receipt was entered.

| Bank side | Amount | Ledger side | Amount |
|-----------|--------|-------------|--------|
| Statement balance | 12,480.00 | Ledger balance | 11,882.00 |
| Less outstanding cheque 0412 | (350.00) | Less bank fee not recorded | (22.00) |
| | | Error: receipt under-recorded | 270.00 |
| Adjusted bank balance | 12,130.00 | Adjusted ledger balance | 12,130.00 |

Both sides agree at 12,130.00. Reconciled, subject to the adjustments below being approved and posted.

**Proposed adjustments:** record bank fee 22.00; correct receipt from 1,580.00 to 1,850.00 (check the remittance advice first).

## Limits and safety

- Proposed adjustments are for the user or reviewer to approve and post. Verify every figure against the source statement; do not rely on the assistant's arithmetic alone.
- Not audit, tax or accounting advice. Unusual items go to the accountant.
- If anything suggests fraud, unauthorised payments or altered records, stop and escalate to the business owner or the appropriate person. Do not alter records to make a reconciliation balance.
- Never force a balance with an unexplained adjustment. An unexplained difference stays visible until it is found.
- Do not paste full account numbers, card numbers or personal details of individuals into an assistant. Mask them.
