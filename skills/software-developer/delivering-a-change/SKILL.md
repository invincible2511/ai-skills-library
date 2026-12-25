---
name: delivering-a-change
description: Takes a ticket, bug report or feature request from understanding and root cause to tested, reviewed code ready to commit. Use when asked to fix a bug, implement a ticket or story, find the root cause of a symptom, or take a request from a rough description to working code; stops before any commit or push.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Delivering a change

Takes a ticket, bug report or feature request from first reading to a tested, self-reviewed change in the working tree. It reads the requirement, finds the cause of a bug, agrees a short plan with the user, implements in small steps, proves the result with tests and hands back a summary with any gaps. It stops before version control actions such as committing, branching or pushing.

## When to use

- The user shares a ticket number, link or pasted description and asks to implement it.
- A bug report, failing test, stack trace or vague symptom needs a cause found and a fix written.
- A feature request or user story needs code, tests and a short hand-over.
- The user says "fix this", "implement this ticket", "take this story to done" or "find the root cause and patch it".
- A change needs to be prepared and checked before someone commits it or opens a pull request.

## When not to use

- The user only wants an existing diff reviewed: use the code review skill instead.
- The change is tested and the user wants it committed, pushed or opened as a pull request: use the pull request skill.
- The user wants an explanation of code or a design document with no code change.
- The task is only to diagnose a failing system or incident with no change requested yet; give the diagnosis and ask whether to proceed to a fix.
- The work is a large architecture decision with no agreed direction; settle the design first, then return here to implement it.

## Inputs to ask for

1. The ticket, issue link, bug report or feature description, including comments and acceptance criteria if any.
2. The repository or module involved, and the relevant files, entry points or logs if known.
3. How to build, lint and run the relevant tests, and the expected versions or environment.
4. What counts as done: observable outcomes, constraints, compatibility needs and anything explicitly out of scope.
5. For a bug, the steps to reproduce, expected and actual behaviour, and any stack trace or failing test.
6. Any existing design decision, style convention or library that the change must follow.
7. The depth wanted: a quick fix for an obvious one-line problem, or the full flow with a plan and self-review.

Ask only for what is missing and cannot be found in the repository. Use placeholders and anonymised examples in place of secrets, customer data or confidential text.

## Steps

1. **Restate the requirement.** Read the ticket and its parent or linked context, not only the title. Write a short acceptance list: one numbered line per outcome a user could notice missing, with how each will be checked later (a command, a test, a manual observation). Keep it visible while working.
2. **Map the code.** Find the entry point and the call path that produces the current behaviour. Read the smallest set of files needed to understand it, plus existing tests around the area. Record file and line anchors for the places you may change.
3. **Find the root cause for a bug.** Reproduce the symptom or trace the exact condition that produces it. Name the line, state and input responsible, and keep alternative causes separate until evidence rules them out. Where practical, write a failing test that demonstrates the cause before changing product code.
4. **Write a short plan before editing.** State the cause, the chosen approach, the files and functions to change, the tests to add, the main risks and anything left out of scope. Show a real design fork with its options and a recommendation. For a one-line obvious fix, say so briefly and proceed.
5. **Get the user's approval.** Share the plan and wait for a reply before changing code, unless the user already approved that exact plan or the fix is the obvious one-line case. Do not start implementing while a design choice is unresolved.
6. **Implement in small steps.** Change one coherent piece at a time and keep each step runnable. Match the surrounding style, naming and error handling. Keep the diff minimal, avoid unrelated clean-ups, do not invent library behaviour or APIs you have not checked, and remove debug output as you go.
7. **Write and update tests.** Cover every acceptance outcome, at least one failure path and the edge cases around empty, missing, invalid, duplicate and boundary input. Tests should assert behaviour, fail if the change is reverted, and avoid depending on timing, order or the network when they do not need to.
8. **Run the checks.** Run the targeted tests first, then the relevant build, lint and broader suite. Read the actual result of each acceptance line rather than a proxy such as "the build passed". Do not report success on a red suite; report failures plainly with the decisive line.
9. **Self-review the diff.** Read every changed line as a reviewer would. Check correctness, edge cases, error handling, security at trust boundaries, test coverage and readability. Confirm comments explain why rather than what, no secrets or personal data are present, and any claim in docs, messages or docstrings matches the code.
10. **Stop and hand back.** Summarise the root cause, the changes by file, the tests run with their results, the acceptance list with each line met or unmet, and any gaps, residual risks or follow-up work. Leave committing, branching and pushing to the user or the pull request skill.

## Output format

```markdown
**Summary:** one or two sentences on the change and whether it is ready.

**Root cause:** for a bug, the exact condition and location; otherwise omit.

**Plan:** shown before coding, with approach, files, tests and risks.

**Changes:**
- `path/file.ext` what changed and why.

**Tests run:**
- command: result or pass count.

**Acceptance:**
1. outcome: met or unmet, with the evidence seen.

**Gaps and risks:** anything unverified, skipped or needing a specialist.

**Next step:** what the user should check; committing and opening a pull request are theirs to request.
```

Keep evidence to the command and its decisive pass line, not full logs. Report anything unmet honestly rather than rounding it up.

## Example

**Input:** A ticket says invoicing downloads are blank when an order has only zero-quantity lines. Expected: the download still contains the table header and the customer name.

**Plan shown:** the column width is calculated by dividing the page width by the total quantity, which is zero for such orders. Use a fixed width when the total is zero and add a test for an invoice with only zero-quantity lines. The user approves.

**Hand-over (abridged):**

```markdown
**Summary:** Invoices with only zero-quantity lines now download with the header and customer name. Ready after your review.

**Root cause:** `invoice/render.py:64` divided the page width by the summed quantity, producing an invalid width for a zero total.

**Changes:**
- `invoice/render.py`: use a fixed column width when the summed quantity is zero.
- `tests/test_invoice_render.py`: new case for an order whose lines all have zero quantity.

**Tests run:**
- `pytest tests/test_invoice_render.py`: 9 passed.
- `pytest tests`: 148 passed.

**Acceptance:**
1. Header and customer name appear on the download: met, asserted in the new test.
2. Non-empty invoices keep their existing layout: met, existing layout tests pass.

**Gaps and risks:** the download was not opened in a desktop PDF reader; the test checks the rendered table content only.
```

## Limits and safety

- The skill works on code the user is allowed to share. Do not request or paste secrets, tokens, customer records or confidential source into tools that are not approved for them; replace values with placeholders.
- A passing test set lowers risk but does not prove the absence of bugs. The hand-over states what was and was not verified, and human review remains necessary.
- Stop and ask when the requirement is contradictory, the change touches authentication, payments, cryptography or regulated personal data without a specialist, or the fix needs a destructive data operation.
- Never commit, amend, branch, push, open a pull request, change a ticket or deploy. The skill leaves the working tree ready for the user to inspect.
- Do not invent acceptance criteria, library behaviour, version details or test results. When a fact cannot be checked from the repository or supplied sources, say so and ask.
- Avoid destructive git commands and broad reformatting. Keep unrelated edits out of the change and respect the repository's licence and conventions.
