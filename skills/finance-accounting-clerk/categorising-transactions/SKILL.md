---
name: categorising-transactions
description: Categorises bank and card transactions against your own chart of accounts, giving a suggested account, confidence, reason and flags for review. Use when a bookkeeper or small business owner has a bank or credit card export to code, wants transactions mapped to ledger accounts, needs an import-ready CSV for accounting software, or wants personal, duplicate, transfer, unclear or possible capital items flagged before posting.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Categorising transactions

Turns a raw bank or card export into a coded list that the user reviews before importing. Every suggestion uses an account from the user's own chart of accounts, says how sure it is and why, and flags anything that should not be posted without a human decision.

## When to use

- Coding a month of bank or card transactions into the ledger.
- Catching up on uncoded transactions in bulk.
- Building payee rules for the accounting software from a history of coded transactions.
- Flagging items for the business owner or accountant to explain.

## When not to use

- Deciding tax treatment, tax codes, deductibility or whether an expense is allowable. Those are for the user's accountant or tax adviser.
- Setting accounting policy, such as the capitalisation threshold or how to treat a loan. The user or their accountant decides; the skill applies their policy.
- Posting directly to the books. The output is a proposal for review.

## Inputs to ask for

Remind the user to remove full account numbers, card numbers and personal details of individuals before pasting. Payee names and descriptions are usually needed; replace individuals' names (for example staff or customers who are people) with a role if possible.

1. The chart of accounts: codes and names, and which accounts are for what if the names are unclear.
2. The transactions: date, description, amount (with sign convention stated: is money out negative?), and which bank or card account they came from.
3. The business: what it does, so that "materials" or "subscriptions" can be read in context.
4. Existing rules or a sample of past coded transactions.
5. The user's capitalisation policy (threshold and asset types) and whether the account is business only or mixed use.
6. The import format required by their software, if known (column names and order, date format).
7. Other accounts the business owns, so transfers between them can be recognised.

## Steps

1. **Validate the data first.** Count rows and total money in and money out. Check the sign convention and date format are consistent. Report anything odd (blank amounts, dates outside the period, mixed currencies) before categorising.
2. **Flag likely duplicates.** Same date, amount and description, or the same amount and payee within a few days. Mark them; never delete them. Some are genuine repeats (two identical purchases), so the user decides.
3. **Recognise transfers and non-expense items.** Movements between the business's own accounts, credit card repayments, loan receipts and repayments, owner contributions and drawings are not income or expenses. Flag them as TRANSFER, LOAN or OWNER and map them to the balance sheet accounts the user names.
4. **Apply the user's existing rules,** then group remaining transactions by payee and categorise each group consistently.
5. **Suggest only accounts that exist.** Use exact codes and names from the chart. If nothing fits, use the user's suspense or "ask" account and flag UNCLEAR; never invent an account.
6. **Rate confidence honestly.**
   - High: payee and description clearly match one account, or an existing rule applies.
   - Medium: plausible match but the payee sells several kinds of things (a general retailer, an online marketplace).
   - Low: description is cryptic, or the amount is unusual for that payee.
7. **Flag for review.**
   - PERSONAL: looks like a personal purchase in a business account.
   - DUPLICATE?: as above.
   - CAPITAL?: an asset purchase that may exceed the user's capitalisation threshold.
   - UNCLEAR: description gives too little to go on.
   - REFUND: money in from a supplier; usually reduces the original expense account, per the user's practice.
8. **Write the reason in a few words** for every line, so the reviewer can agree or correct quickly.
9. **Self-check.** Row count and totals in the output equal the input. Every account code exists in the chart. Every Low confidence line has a flag. Then list questions for the user, grouped by payee so one answer covers many lines.

## Output format

Output as CSV inside a code block, in the user's import format if given, otherwise:

```text
Date,Description,Amount,Bank account,Suggested account code,Suggested account name,Confidence,Flag,Reason
```

Then:

```markdown
**Checks:** [rows in] rows in, [rows out] rows out; money in [total], money out [total]; all codes exist in chart
**Questions for you:** grouped by payee
**Suggested new rules:** payee contains [text] goes to [account], only for High confidence groups
```

## Example

**Input:** Design studio, business current account, money out negative. Chart includes 400 Software subscriptions, 410 Office supplies, 420 Travel, 610 Equipment (asset), 800 Owner drawings, 900 Suspense. Capitalisation threshold set by the user. Three of the lines:

- 03/05 CLOUDSOFT SUBS -29.00
- 08/05 ELECTRO MART -1450.00
- 08/05 ELECTRO MART -1450.00

**Output (abridged):**

```text
Date,Description,Amount,Bank account,Suggested account code,Suggested account name,Confidence,Flag,Reason
03/05,CLOUDSOFT SUBS,-29.00,Business current,400,Software subscriptions,High,,Recurring software subscription
08/05,ELECTRO MART,-1450.00,Business current,610,Equipment,Medium,CAPITAL?;DUPLICATE?,Electronics retailer; amount above stated threshold; same-day identical line
08/05,ELECTRO MART,-1450.00,Business current,610,Equipment,Medium,CAPITAL?;DUPLICATE?,Identical to previous line
```

**Questions for you:** Electro Mart, 8 May: were there two purchases of 1,450.00 or is one a duplicate in the export? What was bought, and is it equipment you will keep for more than a year?

## Limits and safety

- Suggestions only. The user or their bookkeeper reviews every line before anything is imported or posted.
- Not tax, audit or accounting policy advice. Tax codes, deductibility, capital allowances or depreciation rules depend on the country and the business; leave them to the accountant unless the user supplies the mapping.
- Never invent accounts, payees or amounts, and never drop or merge lines. Output totals must equal input totals.
- Do not paste full bank or card numbers, or personal details of individuals, into an assistant. Mask them before sharing.
- Flag personal spending neutrally. Whether it is drawings, a loan to the owner or something else is for the user and their accountant.
