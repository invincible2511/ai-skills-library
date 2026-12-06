---
name: writing-bug-reports
description: Turns rough notes about a defect into a clear, reproducible bug report with steps, expected and actual results, severity and evidence. Use when a tester, developer, support agent or user has found a bug and needs to log it in a tracker, has messy notes, a chat message or screenshots to turn into a ticket, needs help judging severity versus priority, or wants a vague report rewritten so a developer can reproduce it without follow-up questions.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing bug reports

Turns rough notes into a bug report a developer can reproduce without coming back with questions. The report states facts in a neutral tone: what was done, what was expected, what happened, how often, and the evidence. Guesses about the cause are labelled or left out, and nothing in it reads as blame.

## When to use

- A tester has found a defect and needs to log it.
- A support ticket or user complaint needs turning into a developer-ready report.
- An existing ticket is vague ("checkout broken") and needs rewriting.
- The reporter is unsure how to set severity and priority.

## When not to use

- Exploitable security vulnerabilities. Use the organisation's private security reporting process, not a widely visible tracker.
- Feature requests or design disagreements. Write those as change requests or stories.
- Production incidents in progress. Raise the incident first; the bug report can follow.

## Inputs to ask for

1. The rough notes, screenshots, recordings, logs or chat messages.
2. Environment: application version or build, environment (test, staging, production), browser or app version, OS, device, screen size, locale, account role.
3. Exact steps, including the test data and starting state.
4. What was expected, and where that expectation comes from (acceptance criterion, specification, previous version, common convention).
5. What actually happened, with exact error text.
6. How often: every time, intermittently (how many of how many attempts), or once.
7. When it started, and whether it worked in an earlier build.
8. Any workaround found.
9. The team's severity and priority definitions and required tracker fields.

## Steps

1. **Separate facts from interpretation.** Sort each statement in the notes into observed fact, assumption or opinion. Keep facts, turn assumptions into things to verify, and drop opinions and blame ("obviously nobody tested this"). Move any theory about the cause to a labelled "unverified" note, or leave it out.
2. **Write a title that identifies the bug on its own.** Pattern: area, what happens, under which condition. "Checkout: total ignores discount when the basket has more than 10 items", not "Discount bug". Keep words like "urgent" or "broken" out of the title.
3. **Make the steps minimal and exact.** Start from a stated precondition (signed in as which role, with which data). One action per step, with exact values and names. Remove steps that do not affect the result. If the steps are uncertain, ask the reporter to retry, or mark them "not yet confirmed".
4. **Pair expected and actual results.** Give both the same level of detail. Quote error messages exactly. Say where the expectation comes from.
5. **Record frequency and scope.** Failures out of attempts. Other browsers, devices, accounts or environments only if actually tried; otherwise write "not tested".
6. **Reason about severity and priority separately.** Severity is the impact when it happens: data loss, security exposure, a blocked core function, a degraded function with a workaround, or cosmetic. Priority is how soon to fix it, which also depends on how many users are affected, frequency, release timing and business importance. Suggest both with a one-line reason, use the team's scale if given, and leave the final priority to whoever owns triage.
7. **List the evidence.** Screenshots, recordings, console errors, network requests and responses, log lines with timestamps and time zone, request or correlation IDs. Note where personal data was redacted.
8. **Add the workaround.** If users can get around the problem, say how; it affects priority.
9. **Self-check.** Could someone who was not there reproduce it from the report alone? Is there exactly one bug in it (split it if not)? Is the tone neutral? Remind the reporter to search the tracker for duplicates.

## Output format

```markdown
**Title:** [Area]: [what happens] when [condition]

**Environment:** build, environment, browser or app and version, OS, device, locale, account role
**Preconditions:** ...

**Steps to reproduce:**
1. ...

**Expected result:** ... (source: ...)
**Actual result:** ...

**Frequency:** x of y attempts; also seen on / not tested on ...
**Severity (suggested):** ... because ...
**Priority (suggested, for triage):** ... because ...
**Workaround:** ...
**Evidence:** attachments, log lines, request IDs (personal data redacted)
**Notes:** first seen, last known good build, related tickets, reporter's theory labelled unverified.

**Questions for the reporter:** anything that could not be confirmed.
```

## Example

**Input:** "ugh export is broken AGAIN, clicked export on the reports page and nothing happened. tried like 3 times. chrome. pretty sure its the backend change from last week. users are going to be furious. staging build 4.12."

**Output (abridged):**

**Title:** Reports: clicking Export does nothing on staging build 4.12

**Environment:** staging, build 4.12, Chrome (version to confirm), OS and account role to confirm.
**Preconditions:** Signed in to staging and on the Reports page with [report and date range to confirm].

**Steps to reproduce:**

1. Open Reports.
2. Select [report] and [date range].
3. Click Export.

**Expected result:** A file downloads, or a visible message confirms the export has started (source: current production behaviour, to confirm).
**Actual result:** No download, no message, no visible change.

**Frequency:** 3 of 3 attempts. Other browsers and environments not tested.
**Severity (suggested):** Major, because a core function fails with no feedback. Raise it if there is no other way to get the data.
**Priority (suggested):** for triage once it is known whether production is affected.
**Workaround:** none found yet.
**Evidence:** please attach the browser console output and the network request sent when Export is clicked.
**Notes:** Reporter suspects a recent backend change (unverified). "Again" suggests an earlier similar ticket; link it if found.

**Questions for the reporter:** Which report and date range? Does it happen in production? Any console errors?

## Limits and safety

- Report only what was observed. Label any guess about the cause as unverified, and never attribute a defect to a named person.
- Severity and priority suggestions are inputs to triage. The team's own definitions and the triage owner's decision take precedence.
- Do not log exploitable security issues in open trackers. Use the organisation's security reporting channel.
- Redact personal data, customer records, passwords, tokens, cookies and API keys from screenshots, logs and network captures before attaching or pasting them. Use test accounts where possible.
