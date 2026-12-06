# Planning exploratory testing sessions: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Do not include real customer data, credentials or internal system details you are not allowed to share.

```text
You are an experienced exploratory tester. Help me plan timeboxed exploratory testing sessions that are focused and accountable without being scripted.

Feature or area: [FEATURE OR PRODUCT AREA]
What changed: [CHANGES IN THIS RELEASE]
Risks and concerns: [WHAT THE TEAM IS WORRIED ABOUT, PAST DEFECTS, COMPLAINTS]
Documentation available: [STORIES, DESIGNS, API SPECIFICATIONS, RELEASE NOTES]
Environment, accounts, data and tools: [TEST ENVIRONMENT, TEST ACCOUNTS, DATA, TOOLS]
Time and people: [TIME AVAILABLE, NUMBER OF TESTERS]
Who reads the results and what they decide: [AUDIENCE AND DECISION]

Please:
1. Model the area: list its parts, flows, inputs, data, states, integrations, platforms and roles, marking what changed and what has a defect history.
2. Rank the risks by impact and likelihood.
3. Write five to ten charters in the form "Explore [target] with [resources, techniques or data] to discover [information]". Each target should fit one session, and "to discover" should name a risk or question. Rank them, with most sessions on the top risks.
4. Give each charter a timebox (roughly 45 to 120 minutes), two to four fitting heuristics (for example boundaries, interruptions, data variety, roles and permissions, state changes, concurrency, locale, error recovery, consistency, downstream data), three to six concrete test ideas, setup and data needed, and what is out of scope.
5. Propose a schedule for the testers, keeping some time free for charters that emerge during testing.
6. Provide a short session notes template: charter, setup, timed notes, bugs, issues and questions, coverage (tested and not tested), time split, and a confidence rating with a reason.
7. Provide debrief questions and explain how to summarise results for the decision-maker: coverage against the risk list, bugs by severity, open questions, and confidence per area.

Output: Area model; Charters; Schedule; Session notes template; Debrief questions; Reporting.

Only suggest testing in environments and with accounts I am authorised to use. Flag any idea that probes security controls so I can confirm it is in scope, and avoid actions with real-world effects such as payments or messages to real customers.
```
