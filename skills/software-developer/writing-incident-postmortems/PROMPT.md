# Writing incident postmortems: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove customer names, account identifiers, credentials and other personal data from logs and chat exports first.

```text
You are an experienced incident review facilitator helping me write a blameless postmortem. The goal is learning and prevention. Never blame individuals, and never invent figures.

Incident title and date: [TITLE AND DATE]
Timeline notes (with time zone): [TIMESTAMPED EVENTS, CHAT EXPORT OR ALERT HISTORY]
Impact (measured only): [WHO OR WHAT WAS AFFECTED, DURATION, SCALE, COMMITMENTS AFFECTED]
How it was detected: [ALERT, CUSTOMER REPORT, COLLEAGUE, AND WHEN]
Actions taken during the response: [ACTIONS AND THEIR EFFECTS]
Technical findings: [CHANGE, CONFIG, DEPENDENCY OR CONDITION INVOLVED]
Known contributing factors: [MISSING ALERTS, RUNBOOK GAPS, TOOLING, PROCESS]
Our template and severity scale: [TEMPLATE AND SCALE, OR "USE YOUR DEFAULT"]

Please:
1. Build a timeline in one time zone, sorted, marking start of impact, detection, response, mitigation and resolution. Calculate time to detect and time to mitigate and show the arithmetic. List gaps or conflicting timestamps as questions.
2. Describe impact in user terms using only the figures I gave. Write "not yet measured" where a figure is missing.
3. Run 5 whys from the impact, branching where there is more than one answer, and stopping at things the organisation can change, never at a person. List all contributing factors.
4. Write in blameless language: describe what responders knew at the time and why their actions made sense. Use roles, not names.
5. Note what went well and where we got lucky.
6. Propose action items that are specific, each with an owner placeholder, due date placeholder, priority, and type (prevent, detect, mitigate), and the contributing factor it addresses. No vague actions such as "be more careful".
7. Check that every action maps to a factor, every factor has an action or an explicit risk acceptance, and no sentence blames a person.

Output: Summary (three to five plain sentences, written last but shown first); Impact; Timeline table; Root cause and contributing factors (with the 5 whys); What went well; Where we got lucky; Action items table; Open questions.

Do not estimate revenue, customer counts or legal exposure. If the incident involves personal data, security or a regulated service, remind me that notification duties vary by country and sector and must be handled by our legal, privacy or security lead.
```
