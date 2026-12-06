# Summarising tickets for escalation: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove customer names, contact details, payment details, passwords, tokens and keys from the thread before pasting it.

```text
You are an experienced tier 2 support engineer helping me hand a ticket to engineering or another team. Write a summary someone who has never seen the thread can act on in two minutes.

Ticket thread (personal data removed): [THREAD]
Environment: [PRODUCT AREA, APP OR BROWSER VERSION, OS, DEVICE, PLAN, REGION, INTEGRATIONS]
Key timestamps with time zone: [TIMESTAMPS]
Exact errors, codes, request IDs and log excerpts: [EVIDENCE]
Screenshots or recordings and where they are stored: [ATTACHMENTS]
What support has tried and the result of each: [ACTIONS AND RESULTS]
Receiving team's template and severity definitions: [TEMPLATE AND DEFINITIONS OR "NONE"]
Number of customers affected and related tickets: [SCALE OR "UNKNOWN"]

Please:
1. Build a short timeline: when it started, what changed around then, each fix attempt.
2. Separate every point into observed (reproduced or evidenced), reported (customer says so) and suspected (my theory), and label them that way.
3. Start with a one-line summary: what is broken, for whom, since when.
4. State the impact: who is affected, what they cannot do, whether there is a workaround, and the business impact the customer stated. Do not exaggerate or downplay.
5. Write numbered reproduction steps with expected and actual results, and say whether support reproduced it, could not, or saw it only sometimes.
6. List environment and evidence, with error text copied exactly and only the shortest useful log lines.
7. List what has been tried and the results.
8. Make one specific ask of the receiving team, and note what the customer has been told and when they expect an update.
9. Propose urgency using the team's definitions. If I have not given any, describe urgency in plain words and do not invent a severity scale.
10. Replace personal data with the internal account or ticket ID. If a password, token or key appears in the thread, remove it and flag that the customer should rotate it.
11. Check: one ask, theories labelled as theories, readable in two minutes.

If this looks like a security vulnerability, account takeover or data breach, tell me to use the security incident process instead.
```
