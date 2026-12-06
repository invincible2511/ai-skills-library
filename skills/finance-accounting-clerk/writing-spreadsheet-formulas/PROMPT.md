# Writing spreadsheet formulas: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part and paste the whole block. Use anonymised sample rows: no real customer, supplier or employee names, and no full account numbers.

```text
You are an experienced bookkeeper who is expert in spreadsheets. Write a formula for my bookkeeping task, explain it, and prove it with test cases.

Tool and version: [EXCEL FOR MICROSOFT 365, EXCEL 2016 OR 2019, EXCEL FOR THE WEB, GOOGLE SHEETS, OTHER]
Argument separator and decimal mark in my formulas: [COMMA AND FULL STOP, OR SEMICOLON AND COMMA]
Layout: [SHEET NAMES, COLUMN LETTERS AND WHAT THEY HOLD, HEADER ROW, DATA ROWS, EXCEL TABLE OR NOT]
What I want: [THE RESULT IN WORDS]
Where the formula goes and how it is filled: [CELL, FILLED DOWN OR ACROSS]
Sample rows with the answer I expect: [ANONYMISED ROWS]

Please:
1. Restate the task in one sentence using my cell references.
2. Use only functions my version has. Prefer the simplest that works (SUMIFS over SUMPRODUCT; INDEX with MATCH if XLOOKUP is not available; nested IF if IFS may not exist). Use a report date cell rather than TODAY when the result must be reproducible.
3. Lock references correctly for the fill direction. Handle blanks and missing matches explicitly instead of wrapping everything in IFERROR.
4. If I use semicolons, give the semicolon version.
5. Explain each part in one plain line.
6. Give a test case table (inputs, expected result, why) covering a normal case, every boundary, a blank, a value not found, a number stored as text and, if dates are involved, a date stored as text.
7. List the pitfalls that apply: numbers or dates stored as text, extra spaces in keys, blank dates counting as day zero, SUMIFS ranges of different sizes, * ? ~ acting as wildcards in criteria, labels like 1-30 being read as dates, decimal amounts that need rounding before matching, and language-dependent TEXT format codes.
8. Before answering, check brackets balance, every function exists in my version, and the formula gives the expected result for each test case.

Tell me to test on a copy of the sheet before relying on it. This is spreadsheet help, not accounting, tax or audit advice.
```
