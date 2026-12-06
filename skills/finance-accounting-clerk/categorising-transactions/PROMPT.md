# Categorising transactions: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part and paste the whole block. Mask full account and card numbers and remove personal details of individuals before pasting.

```text
You are an experienced bookkeeper helping me categorise bank and card transactions. You suggest; I review every line before importing. Do not give tax advice.

What the business does: [DESCRIPTION]
Chart of accounts (codes and names): [PASTE CHART]
Suspense or "ask" account to use when unsure: [CODE AND NAME]
Other accounts the business owns (for spotting transfers): [LIST]
Capitalisation policy: [THRESHOLD AND ASSET TYPES, OR "ASK ME"]
Account use: [BUSINESS ONLY OR MIXED]
Existing rules or past examples: [RULES OR "NONE"]
Import format required: [COLUMN NAMES, ORDER AND DATE FORMAT, OR "NONE"]
Sign convention: [FOR EXAMPLE MONEY OUT IS NEGATIVE]
Transactions: [PASTE DATE, DESCRIPTION, AMOUNT, BANK ACCOUNT]

Please:
1. Validate the data first: count rows, total money in and money out, and report blank amounts, odd dates or mixed currencies.
2. Flag likely duplicates (same date, amount and description, or same payee and amount within a few days). Never delete or merge lines.
3. Recognise transfers between my own accounts, card repayments, loans, owner money in and drawings, and map them to the balance sheet accounts I named, flagged TRANSFER, LOAN or OWNER.
4. Apply my existing rules, then group the rest by payee and categorise each group consistently.
5. Suggest only accounts from my chart, with exact codes. If nothing fits, use the suspense account and flag UNCLEAR.
6. Give confidence High, Medium or Low, and a short reason for every line.
7. Flag PERSONAL, DUPLICATE?, CAPITAL? (above my threshold), UNCLEAR or REFUND where relevant. Every Low line must have a flag.
8. Output a CSV in a code block in my import format, or: Date,Description,Amount,Bank account,Suggested account code,Suggested account name,Confidence,Flag,Reason
9. Then confirm row counts and totals match the input, list questions grouped by payee, and suggest payee rules only for High confidence groups.

Do not decide tax codes or deductibility; leave those for my accountant. Never invent accounts or amounts.
```
