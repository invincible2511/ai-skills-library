---
name: summarising-tickets-for-escalation
description: Condenses a long support ticket thread into a handoff summary for engineering or tier 2, covering impact, reproduction steps, evidence and the ask. Use when a support agent needs to escalate a bug, outage, data problem or complex account issue, raise an internal bug report from a messy customer conversation, hand a case to another shift or team, or brief a developer without making them read the whole thread, while removing personal data the receiving team does not need.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Summarising tickets for escalation

Helps a support agent hand a case to engineering or tier 2 so that it can be picked up and acted on in a couple of minutes. The summary separates what was observed from what the customer said and from what the agent suspects, and ends with one clear request.

## When to use

- A ticket needs to go to engineering, a product team, tier 2 or a specialist team.
- A thread has grown long and nobody new can follow it.
- A case is being handed to another shift or region.
- Several customers report the same thing and the agent wants one clear report to link them to.

## When not to use

- Suspected security vulnerabilities, account takeovers or data breaches. Follow the company's security incident process; do not put details in a general queue or channel.
- Major outages already being handled through an incident process. Add to that incident instead of opening a parallel escalation.
- Complaints that need a formal complaints process rather than a technical fix.

## Inputs to ask for

1. The full ticket thread, with personal data removed or ready to be removed.
2. Environment: product area, app or browser version, operating system, device, plan, region, integration in use.
3. Timestamps of key events, with time zone.
4. Exact error messages, codes, request or trace identifiers, and log excerpts.
5. Screenshots or recordings available, and where they are stored.
6. What support has already tried, and the result of each.
7. The receiving team's escalation template, severity definitions and required fields, if any.
8. How many customers are affected, and links to related tickets, if known.

## Steps

1. **Read the whole thread and build a timeline.** Note when the problem started, what changed around then (an update, a setting, a new integration), and each attempt to fix it.
2. **Sort every statement into three groups.** Observed (support reproduced it, or there is a log or screenshot), reported (the customer says so), and suspected (the agent's theory). Label them that way in the summary. Engineers lose hours chasing a guess presented as fact.
3. **Write a one-line summary.** What is broken, for whom, since when: "Scheduled exports fail with error 504 for one customer on the annual plan since 3 June."
4. **State the impact plainly.** Who is affected, what they cannot do, whether there is a workaround, and the business impact the customer has stated. Do not exaggerate; do not downplay.
5. **Write reproduction steps.** Numbered, starting from a clear state, with expected and actual results. Say whether support reproduced it, could not, or saw it only sometimes. If not reproduced, say what was tried.
6. **List environment and evidence.** Versions, platform, identifiers, error text copied exactly, the shortest log excerpts that show the problem, and where attachments are stored.
7. **Record what has been tried.** Each action and its result, so nobody repeats it.
8. **Make one specific ask.** For example: find the cause, fix it, correct the data on one account, confirm whether this is expected behaviour, or give support a customer-facing update by a set time. Also note what the customer has been told and when they expect to hear back.
9. **Propose urgency using the team's own definitions.** If the agent has not provided them, describe the urgency in plain terms and do not invent a severity scale. Mention deadlines (contract dates, events) only if the customer or account team stated them.
10. **Minimise personal data.** Replace names, emails, phone numbers, addresses and payment details with the internal account or ticket identifier the receiving team uses. Remove passwords, tokens and API keys from logs; if the customer shared one, flag that it should be rotated. Keep only what is needed to investigate, as company policy allows.
11. **Self-check.** Could someone who has never seen the thread act on this in two minutes? Are observed, reported and suspected clearly separated? Is there exactly one ask?

## Output format

```markdown
**Summary:** one line, what, who, since when
**Ask:** the one thing needed from the receiving team, and by when
**Proposed urgency:** using the team's definitions, with one line of reasoning

**Impact:** who, what they cannot do, workaround (yes or no), scale
**Environment:** ...
**Reproduction**
1. ...
Expected: ... | Actual: ... | Reproduced by support: yes / no / intermittent

**Evidence:** error text, identifiers, log excerpts, attachments
**Already tried:** action, result
**Observed / reported / suspected:** ...
**Customer has been told:** ... | **Next customer update due:** ...
**Account reference:** internal identifier only
```

## Example

**Input:** A 40 message thread. Customer's weekly scheduled export has failed for two weeks; manual export works. Support reproduced the failure on the customer's account but not on a test account. The customer shared an API key in message 12. Agent suspects the report is too large since the customer added 3 years of data.

**Output (abridged):**

**Summary:** Weekly scheduled export fails for one account since [date]; manual export of the same report works.
**Ask:** Find the cause and confirm whether a size limit applies to scheduled exports. Customer update promised by [day].
**Proposed urgency:** [team severity level]. Single account, workaround exists (manual export), but it affects a weekly report the customer depends on.
**Reproduction:** 1. On account [internal ID], open the scheduled export. 2. Select **Run now**. Expected: file delivered. Actual: job shows Failed, no error text. Reproduced by support: yes on this account, no on a test account.
**Observed / reported / suspected:** Observed: failure on this account only. Reported: started two weeks ago. Suspected: report size, after a large data import.
**Note:** the customer posted an API key in the thread; it has been removed from this summary. Recommend the customer rotates it.

## Limits and safety

- Label theories as theories. The summary should never present a guess about root cause as a finding.
- Follow the company's severity, escalation and incident processes; this summary feeds them, it does not replace them.
- Security issues and personal data incidents go through the security process, not a normal escalation queue.
- Remove personal data before pasting a thread into the assistant, and follow the company's rules on AI tools. Never paste passwords, tokens, keys or full payment details.
