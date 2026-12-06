---
name: writing-incident-postmortems
description: Turns an incident timeline and notes into a blameless postmortem with impact, root cause, contributing factors and action items with owners and dates. Use when a team needs an incident review, post-incident report or retrospective after an outage, degradation, data problem or failed deploy, has chat logs, alerts and notes to turn into a document, or wants help running 5 whys, removing blame from a draft, or writing action items that will actually get done.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing incident postmortems

Helps a team turn the raw material of an incident (chat logs, alerts, timestamps, notes) into a blameless postmortem: what happened, who and what was affected, why it happened at several levels, and specific actions with owners and dates. The point is learning and prevention, not fault.

## When to use

- After an outage, slowdown, data loss or corruption, failed deployment or near miss the team wants to learn from.
- A responder has a timeline and notes and needs a draft before the review meeting.
- A draft postmortem needs checking for blame, missing impact or weak action items.

## When not to use

- During the incident. Restore service first; the postmortem comes after.
- Security or privacy breaches with legal, regulatory or contractual reporting duties. The security, legal or privacy lead decides what is written, where, and who sees it. Help with the internal learning review only once they agree.
- Performance management. A blameless postmortem must never be used as evidence against individuals.

## Inputs to ask for

1. Timeline: timestamped events from first impact to resolution, with the time zone. Raw chat exports and alert history are fine.
2. Impact: which users, customers or systems; duration; scale (failed requests, affected orders or records); any service level or contractual commitment affected. Only figures the team has measured.
3. Detection: how the team found out (alert, customer report, colleague) and when impact actually began.
4. Actions taken during the response and their effects.
5. Technical findings: the change, config, dependency or condition involved.
6. Known contributing factors: missing alerts, unclear runbook, tooling gaps, handover or staffing issues.
7. The organisation's postmortem template and severity scale, if they have them.

## Steps

1. **Build the timeline first.** Convert every timestamp to one time zone and sort them. Mark the key moments: start of impact, detection, response start, mitigation, full resolution. Work out time to detect and time to mitigate and show the arithmetic. Raise gaps and conflicting timestamps as questions.
2. **Write impact in user terms.** Who could not do what, for how long, and how many, using measured figures only. If a number is unknown, write "not yet measured" and add an action to measure it.
3. **Write the summary last, place it first.** Three to five sentences a non-engineer can follow: what broke, the impact, the cause in plain words, how it was fixed, and the most important follow-up.
4. **Find causes with 5 whys.** Start from the impact and ask why repeatedly. Branch when there is more than one answer. Stop at something the organisation can change (a process, a check, a design, a tool), never at a person. Expect several contributing factors, and say so when "the root cause" is a simplification.
5. **Remove blame and hindsight.** Rewrite "Sam forgot to run the check" as "the deploy process has no step that runs the check". Describe what responders knew and saw at the time, and why their actions made sense then. Use roles rather than names unless the team's culture prefers names, and never attach a mistake to a person.
6. **Record what went well and where the team got lucky.** These are cheap to reinforce, and luck is a risk that will not repeat.
7. **Write action items that will get done.** Each specific, with a named owner (person or team), a target date, a priority and a ticket. Cover prevention (stop it recurring), detection (find out sooner) and mitigation (reduce impact or speed recovery). A few actions that address real causes beat many that do not. "Be more careful" and "improve monitoring" are not action items.
8. **Self-check.** Every action maps to a contributing factor. Every factor has an action or an explicit decision to accept the risk. No sentence blames a person. Every figure is sourced. Open questions are listed.

## Output format

```markdown
# Postmortem: [short title] ([date])

**Status:** draft | reviewed | actions complete
**Severity:** [your scale]  **Authors:** ...  **Incident lead:** ...

## Summary
## Impact
- Who and what was affected / Duration (start, end, total) / Scale (measured) / Commitments affected

## Timeline ([time zone])
| Time | Event | Source |
|------|-------|--------|
Time to detect: ...  Time to mitigate: ...  Time to resolve: ...

## Root cause and contributing factors
5 whys, then contributing factors as a list.

## What went well
## Where we got lucky

## Action items
| # | Action | Type (prevent, detect, mitigate) | Factor addressed | Owner | Due | Priority | Ticket |
|---|--------|------|------------------|-------|-----|----------|--------|

## Open questions
```

## Example

**Input:** "Deploy at 14:02 UTC changed DB connection pool size via env var. 14:10 checkout error rate up. 14:25 support posts in the eng channel. 14:31 on-call paged manually. 14:40 rolled back, errors normal by 14:44. Pool size was 5 instead of 50 (typo). Alerts only on CPU, not on checkout errors. About 1,800 failed checkout requests in logs."

**Output (abridged):**

**Summary:** For 34 minutes, part of checkout traffic failed because a configuration change shipped a database connection pool ten times smaller than intended. The team learned of it from customer support rather than monitoring. Rolling back restored service. The key follow-ups are validating config values before deploy and alerting on checkout errors.

**Impact:** Checkout errors from 14:10 to 14:44 UTC (34 minutes). About 1,800 failed checkout requests in the logs. Number of distinct customers affected: not yet measured.

**Timeline (UTC):** 14:02 deploy including pool change. 14:10 error rate rises. 14:25 support reports it. 14:31 on-call paged. 14:40 rollback. 14:44 errors back to normal. Time to detect: 15 minutes (14:10 to 14:25). Time to mitigate: 34 minutes (14:10 to 14:44).

**5 whys:**

1. Why did checkouts fail? Requests timed out waiting for a database connection.
2. Why? The pool allowed 5 connections instead of 50.
3. Why? A typo in an environment variable was deployed.
4. Why was it not caught? Config values are not validated or reviewed like code.
5. Why did detection take 15 minutes? Alerts cover CPU, not checkout error rate.

| # | Action | Type | Owner | Due | Priority |
|---|--------|------|-------|-----|----------|
| 1 | Validate pool settings against allowed ranges at deploy time | Prevent | Platform team | [date] | High |
| 2 | Alert on checkout error rate above an agreed threshold | Detect | Payments team | [date] | High |
| 3 | Add "page on-call" to the support escalation runbook | Mitigate | Support lead | [date] | Medium |

## Limits and safety

- Blameless means the document describes systems and decisions, not personal failings. Do not name individuals as causes or include judgements about performance.
- Use only measured impact. Never estimate revenue loss, customer counts or legal exposure unless the team supplies the figures and the method.
- Incidents involving personal data, security, safety or regulated services may carry notification duties that vary by country and sector. Do not advise on them; refer to the organisation's legal, privacy or security lead.
- The draft is for the team to review. Causes must be confirmed by the people who investigated.
- Remove customer names, account identifiers, personal data, credentials and secrets from logs before pasting them, and use roles instead of names if the document will be widely shared.
