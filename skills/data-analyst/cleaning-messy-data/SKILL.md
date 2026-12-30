---
name: cleaning-messy-data
description: Plans the cleaning of a messy table or export, with checks for duplicates, missing values, mixed formats and impossible entries, and a log of every change. Use when an analyst or anyone with a CSV or Excel file has inconsistent names, dates in different formats, blank cells, double rows or totals that do not match, or needs data made ready before analysis.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Cleaning messy data

Plans and documents the cleaning of a messy table or export while the original stays untouched. The assistant profiles the file first, asks what a row stands for, decides each fix with a stated reason, and produces a repeatable script or step list plus a cleaning log for review.

## When to use

- A CSV, spreadsheet or database export has duplicates, blanks, mixed date or number formats, inconsistent labels or impossible values.
- Totals do not match a trusted figure and the cause may be in the data.
- Preparing a table for analysis, a report or a load into another system.
- Recording what was changed in a data set so a reviewer can follow and approve it.

## When not to use

- Choosing or interpreting a statistical test, sampling plan or model; that is a separate analysis task.
- Making a SQL query faster or redesigning indexes; the method is different.
- Matching a ledger to a bank statement or accounting books; use the reconciliation skill, which has its own approval rules.
- Repairing the source system itself. This works on a copy of an extract; the system owner fixes the source.

## Inputs to ask for

Before anything else, remind the user not to paste personal or confidential data. Ask for an anonymised sample or placeholders for names, contact details and identifiers, and keep any mapping key separate from the working file.

1. What one row stands for (a person, a visit, an invoice line?) and which columns should identify it. Ask this first; most cleaning mistakes start with a wrong assumption about the key.
2. Where the data comes from (system export, manual form, copy-paste) and who owns it.
3. What the data will be used for and the decision it feeds, so you know how strict to be.
4. A trusted total for the main measure, such as a finance report, sign-in sheet or system count, with the period it covers.
5. The meaning of codes, units and known placeholders, and which values are legitimate (zero, "not applicable", "unknown").
6. Rules that vary by country or organisation, such as date order, decimal mark, currency and postcode format. Ask; do not infer them from the file.
7. The raw file or a representative sample with the same formatting, and the threshold for flagging old or unusual values.

## Steps

1. **Freeze the original.** Never edit the raw file in place. Keep it in a raw folder, record its name, date received, row count and a checksum if available, and work on a copy. Make every change repeatable through a script, a query or a recorded list of steps, so another person can rerun raw to cleaned.
2. **Ask what a row stands for and what the key is before looking at values.** Write both down. If the user cannot say, stop and ask; a guess about the key makes every duplicate decision unreliable.
3. **Profile before fixing.** For each column, report the type the tool reads, row and column counts, count and share of blanks and placeholders, distinct values, smallest and largest (and whether they are plausible), and the top values with counts. Also count rows sharing the key. Run the same profile again after cleaning. Check any total the file claims, such as a footer or formula, against the rows actually present.
4. **Decide each problem against the source and the key, and record the reason.**
   - Exact duplicates (every column equal) versus the same key with different values. Remove exact duplicates only after checking the source. Never average conflicting rows or silently pick one: settle it from the source, and if the source does not settle it, hold both for the owner.
   - Blanks: tell missing (unknown), zero (a real event that counts as none) and "not applicable" apart. Do not fill all blanks with zero or a mean by default; mark them and ask.
   - Possible placeholders such as 999, 9999-01-01, 1900-01-01, "-" or "test": confirm with the owner, since 999 can be a real quantity, then replace with blank plus a status flag. Record N/A as "not applicable" if that is what it means. List the placeholder values found so later exports can be searched for them.
   - Dates: choose one format and state the source's day-month or month-day order. Where both readings are possible, such as 04/03/2026, do not guess; check the source rules or flag the row. Impossible dates such as 31 February are errors, not missing values.
   - Numbers stored as text, decimal commas, currency signs, thousands separators, brackets for negatives and units inside the cell: convert in a stated order, log the rule, and recheck totals. Leading zeros in codes (postcodes, product or account-like references) are lost when a spreadsheet reads them as numbers; restore them as text at the known width and do not invent the width.
   - Text labels: trim spaces, normalise letter case where the code list requires it, and check look-alike letters and accents before merging categories. Merge two labels only when the owner confirms they mean the same thing.
   - Mixed units (kg and lb, minutes and hours): convert to one unit using a factor from the source, keep the original column, and put the factor in the log.
5. **Treat filling missing values as a decision that changes results.** If the user asks for imputation, say that counts, averages and totals will move, show the effect, name the method and the approver, and keep a flag column showing which rows were filled. Prefer leaving the value blank with a clear status so analysis can exclude it openly.
6. **Check outliers against the source before removing anything.** A strange value may be a keying error, a different unit, or the most important real record (a large refund, a long stay, a one-off event). Find the original entry or ask the owner. If it is genuine, keep it and say why; never cap or delete it without approval.
7. **Stop when a fix would change meaning or cannot be verified.** If the key is unknown, a conflict cannot be settled from the source, or two readings of a date, name or unit stay plausible, keep the row with a flag and list it as a query. Do not drop unexplained rows to make totals agree.
8. **Run checks after cleaning.** Compare row count before and after, and account for every lost row by rule. Confirm the key is unique on the rows that remain. Recompute totals against the trusted figure and explain any remainder. Check codes fit the allowed list, dates fall in the expected period, and no new placeholders appeared. Compare a small random sample (for example 10 rows, including rows touched by several rules) with the raw source by eye.
9. **Write the cleaning log** with one line per rule: rule, column, rows affected, reason and who decided. Keep open queries in a separate list with an owner. Store the log beside the cleaned file and version both.
10. **Self-check.** The raw file is untouched; every change can be rerun from raw to cleaned; row counts and totals reconcile; every removed or changed row has a reason; unresolved rows are visible, not hidden.

## Output format

```markdown
**Source:** [file or sample] | **Sheet or table:** [name] | **Rows in:** [n] | **Rows out:** [n] | **Key:** [columns]
**Owner of data:** [role] | **Trusted figure:** [measure, value, period] | **Prepared by:** [role] | **Date:** [date]

**Profile before cleaning**
| Column | Type read | Blanks or placeholders | Distinct | Smallest | Largest | Top values |
|--------|-----------|------------------------|----------|----------|---------|------------|

**Decisions and queries**
| Issue | Rule applied | Rows affected | Reason | Decision maker or query owner |
|-------|--------------|---------------|--------|-------------------------------|

**Cleaning log**
| Rule | Column | Rows affected | Reason | Who decided |
|------|--------|---------------|--------|-------------|

**Checks after cleaning**
| Check | Before | After | Expected from source | Result |
|-------|--------|-------|----------------------|--------|

**Open queries:** row or key, field, what is unclear, owner
```

## Example

**Input (abridged, invented):** A volunteer coordinator supplies a weekly shift export with 12 rows and columns volunteer_id, name, shift_date, hours, site and notes. The key is volunteer_id plus shift_date: one volunteer works on several days, and the coordinator confirmed that nobody works two shifts on one day. Otherwise the key would also need site or start time. The trusted figure is the paper sign-in sheet total of 21.0 hours for shifts with clear dates.

**Findings and decisions:**

- One row is identical in every column to another, confirmed against the source as an export glitch. Removed. Rows affected: 1.
- One volunteer has two rows for the same date with different hours, 4 and 5. The sign-in sheet shows 4, so that row is kept and the row with 5 is held for the coordinator to confirm; no averaging. Rows affected: 1.
- One hours cell is blank and the notes say "hours to confirm"; another row has hours 0 with the note "did not attend". The zero is kept as a real zero; the blank is flagged missing, not filled. Rows affected: 1.
- One date is 9999-01-01. Replaced with blank and flagged "DATE TO CONFIRM"; its 2 hours stay visible but unconfirmed. Rows affected: 1.
- Dates include 2026-03-02 and 13/03/2026, which can only be day-month and becomes 2026-03-13. A third date, 04/03/2026, could be 4 March or 3 April, so it is blanked and flagged for the source, not guessed. Rows affected: 2.
- One site has a trailing space and is trimmed. Rows affected: 1.

**Numbers:** 12 rows in. One exact duplicate removed and one conflicting row held leaves 10 rows. Of those, 7 rows have clear dates and confirmed hours: 4, 3.5, 4, 0, 4, 3 and 2.5. These sum to 21.0, matching the sign-in sheet exactly. The other 3 rows hold queries: one blank hours, one ambiguous date with 3.5 hours, and one placeholder date with 2 hours. The 9 rows with a number total 26.5 hours; 21.0 confirmed plus 3.5 plus 2 equals 26.5. The 5 hours in the held conflict are excluded and listed. Keys are unique among the 10 remaining rows once the two blanked dates are left as queries.

## Limits and safety

- Not statistical, accounting or legal advice. Date order, decimal marks, currency, personal identifiers and record retention rules differ by country and organisation, so ask the user and check local rules.
- Do not paste personal or confidential data. Work with placeholders, a sample whose names and identifiers are replaced, or an approved secure environment; keep any re-identification key separate.
- The assistant cannot verify a source it cannot see. Flag conflicts, outliers and impossible values for the owner rather than resolving them by assumption.
- Never overwrite the raw file, silently fill blanks or force totals to agree. If cleaning materially changes a reported total, tell the owner before anyone relies on it.
- A qualified analyst, data owner or privacy officer should approve changes to sensitive or regulated data and confirm what may be kept or shared.
