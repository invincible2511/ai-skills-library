---
name: writing-spreadsheet-formulas
description: Writes and explains Excel or Google Sheets formulas for bookkeeping tasks, with test cases, pitfalls and the right separators for your locale. Use when a bookkeeper or accounts clerk needs a lookup, SUMIFS or COUNTIFS total, ageing buckets for receivables or payables, date or month-end handling, bank to ledger matching, duplicate checks, text-to-number fixes, or wants an existing formula explained or debugged.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing spreadsheet formulas

Gives a working formula for a specific bookkeeping job in the user's actual sheet, explains it piece by piece, and proves it with test cases, including the awkward ones (blanks, text that looks like numbers, dates stored as text). Formulas that silently return a wrong total are worse than ones that error, so the test cases matter as much as the formula.

## When to use

- Looking up a supplier, account or rate from another table.
- Totalling by account, customer, month or category with SUMIFS or COUNTIFS.
- Ageing receivables or payables into buckets as at a report date.
- Converting dates, finding month start and end, building period labels.
- Matching bank lines to ledger lines, or flagging duplicates.
- Explaining or fixing a formula someone else wrote.

## When not to use

- Building a full financial model or forecast. That needs design decisions beyond one formula.
- Macros, scripts or database queries. Different tools, different risks.
- Deciding the accounting treatment the formula implements (for example what counts as overdue for a provision). The user or their accountant sets the rule.

## Inputs to ask for

1. **Which tool and version:** Excel for Microsoft 365, an older Excel version (2016, 2019), Excel for the web, Google Sheets, or something else. This decides which functions exist (XLOOKUP and dynamic arrays are not in older Excel).
2. **Locale:** whether the user's formulas use commas or semicolons between arguments, and comma or full stop as the decimal mark. Excel takes the list separator from the operating system's regional settings; Google Sheets takes it from the spreadsheet locale setting. Some language versions of Excel also show translated function names.
3. **Layout:** sheet names, column letters, header row, first and last data row, whether data is in an Excel Table.
4. **What the result should be,** in words, and an example row with the expected answer.
5. **A few sample rows,** anonymised, including any odd ones the user knows about.
6. **Where the formula goes** and whether it will be filled down, across or both.

Ask the user to replace customer and supplier names with neutral labels and mask account numbers before pasting sample data.

## Steps

1. **Restate the task** as one sentence with cell references: "In F2, return the number of days invoice 2 is overdue as at the date in H1."
2. **Pick functions the user's version has.** Prefer the simplest that works: SUMIFS over SUMPRODUCT, INDEX with MATCH where XLOOKUP is not available, nested IF where IFS may not exist. Avoid volatile functions such as TODAY in reports that must be reproducible; use a report date cell instead.
3. **Write the formula** with correct absolute and relative references for the fill direction, and guard against blanks and missing matches explicitly instead of wrapping everything in IFERROR, which hides real errors.
4. **Give the locale version.** If the user uses semicolons, give the formula with semicolons. Mention that array constants in braces also use locale-specific separators, and avoid them where a plain alternative exists.
5. **Explain it in parts.** One line per argument or nested function, in plain words.
6. **Write test cases.** A small table of input rows and the expected result, covering: a normal case, each boundary (for ageing, exactly 0, 30, 31, 60, 61, 90, 91 days), a blank, a not-found value, a number stored as text, and a date stored as text if dates are involved. Tell the user to enter them in a copy of the sheet and compare.
7. **List the pitfalls** that apply to this formula. Common ones:
   - Numbers or dates stored as text do not match or sum. Check with ISNUMBER.
   - Extra spaces in lookup keys. Clean with TRIM in a helper column.
   - Blank dates count as day zero, so a blank due date looks very overdue.
   - SUMIFS and COUNTIFS ranges must be the same size.
   - Criteria text containing `*`, `?` or `~` acts as a wildcard.
   - Labels such as `1-30` can be read as dates; use `1 to 30` instead.
   - Decimal amounts that look equal may differ in the last digit after calculations. Round to two places before matching.
   - TEXT format codes are language-dependent in Excel.
8. **Self-check before answering.** Brackets balance, every function exists in the stated version, ranges are the same size, references lock in the right places for filling, and the formula gives the expected answer for each test case when worked through by hand.

## Output format

```markdown
**Task:** [one sentence with cell references]
**Tool and locale:** [tool, version, separator]

**Formula for [cell], fill [down/across]:**
`=...`
**Semicolon version (if needed):** `=...`

**How it works:** one line per part

**Test cases**
| Inputs | Expected result | Why |
|--------|-----------------|-----|

**Watch out for:** pitfalls that apply here
```

## Example

**Input:** Google Sheets, English (UK) locale with commas. Invoices sheet: D is due date, E is amount outstanding, H1 holds the report date. Wants days overdue in F and an ageing bucket in G, filled down.

**Output (abridged):**

**Formula for F2:** `=IF(OR(E2=0, D2=""), "", MAX(0, $H$1-D2))`
**Formula for G2:** `=IF(F2="", "", IF(F2=0, "Current", IF(F2<=30, "1 to 30", IF(F2<=60, "31 to 60", IF(F2<=90, "61 to 90", "Over 90")))))`
**Semicolon version of F2:** `=IF(OR(E2=0; D2=""); ""; MAX(0; $H$1-D2))`

**How it works:** F2 returns blank for paid invoices or missing due dates, otherwise the days between due date and report date, with not-yet-due invoices shown as 0. `$H$1` is locked so it stays fixed when filled down. G2 turns the days into a label, checking the smallest bucket first.

| Due date | Outstanding | Report date | F | G |
|----------|-------------|-------------|---|---|
| 15/04 | 500 | 30/04 | 15 | 1 to 30 |
| 31/03 | 200 | 30/04 | 30 | 1 to 30 |
| 30/03 | 200 | 30/04 | 31 | 31 to 60 |
| 10/05 | 300 | 30/04 | 0 | Current |
| (blank) | 100 | 30/04 | (blank) | (blank), and investigate the missing date |
| 01/01 | 0 | 30/04 | (blank) | (blank) |

**Watch out for:** due dates imported as text will make the subtraction fail; check with `=ISNUMBER(D2)`. To total a bucket, use `=SUMIFS($E:$E, $G:$G, "31 to 60")`.

## Limits and safety

- Test every formula on a copy of the sheet against known answers before relying on it for a ledger, report or payment run.
- Formulas implement rules; they do not decide them. Ageing thresholds, provisions and accounting treatment come from the user or their accountant. This is not accounting, tax or audit advice.
- Function availability and separators differ by tool, version and locale. Confirm both before trusting the syntax.
- Do not paste real customer, supplier or employee details, or full account numbers, into an assistant. Use anonymised sample rows.
