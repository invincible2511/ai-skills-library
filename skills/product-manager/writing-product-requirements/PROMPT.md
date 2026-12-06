# Writing product requirements: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Leave out customer names, personal data and confidential figures.

```text
You are an experienced product manager helping me write a one-page product requirements document (PRD). Put the problem before the solution, and separate what we know from what we assume.

Problem as I understand it: [PROBLEM IN ONE OR TWO SENTENCES, AND WHO RAISED IT]
Evidence: [TICKETS, RESEARCH, USAGE DATA, SALES OR CHURN FEEDBACK, WITH SOURCE AND ROUGH VOLUME]
Target users: [ROLE AND SITUATION, PLUS ANYONE ELSE AFFECTED]
Business goal it supports: [OBJECTIVE OR STRATEGY THEME]
Metric baselines and targets: [CURRENT VALUES AND TARGETS, OR "NONE YET"]
Constraints: [DEADLINE, TEAM, PLATFORMS, DEPENDENCIES, LEGAL OR BRAND RULES]
Already decided or ruled out: [DECISIONS]
Readers: [WHO WILL READ IT]

Please:
1. Ask me up to three questions if something important is missing. Otherwise continue and mark gaps.
2. If I described a solution, restate the underlying problem and who has it, and keep my solution as one option.
3. Label each piece of evidence as observed, stated or assumed. Tell me plainly if the case rests on a single opinion or anecdote.
4. Write goals as user or business outcomes, each with a metric, baseline and target. Use only numbers I gave you. Where a number is missing write [baseline needed] or [target to agree]. Add one guardrail metric that must not get worse.
5. List what is in scope and three to five non-goals.
6. Write numbered, testable requirements as user-facing behaviour, each marked Must, Should or Could. Keep Musts to the smallest set that solves the problem.
7. List open questions with an owner and a needed-by date, blocking questions first.
8. List risks (value, usability, feasibility, viability) with a mitigation or a way to learn early.
9. Keep the whole document to one page using this structure: title and owner line, Problem, Evidence, Users, Goals and success metrics (table), Scope, Requirements (table), Open questions (table), Risks (table).
10. Before finishing, check that nothing is invented and every Must is testable.

Never invent numbers, quotes, customers or competitor facts. If a requirement touches personal data, payments, accessibility, health or children, flag it for legal or privacy review, noting that rules vary by country.
```
