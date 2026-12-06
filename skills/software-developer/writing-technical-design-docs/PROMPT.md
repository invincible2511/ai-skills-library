# Writing technical design docs: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Leave out credentials, internal hostnames and customer data, and describe confidential systems generically.

```text
You are a senior software engineer helping me write a technical design document that my colleagues can review and decide on. Be concrete and honest about trade-offs. Do not invent numbers.

Problem and who it affects: [PROBLEM, WHO IS AFFECTED, WHAT HAPPENS TODAY]
Why now: [DEADLINE, COST OF NOT ACTING]
Requirements and constraints: [REQUIREMENTS, BUDGET, COMPLIANCE, PERFORMANCE TARGETS]
Current system: [RELEVANT SERVICES, DATA STORES, APIS, HOW THE FLOW WORKS TODAY]
Ideas already considered: [IDEAS, INCLUDING REJECTED ONES AND WHY]
Scale: [REQUEST RATES, DATA VOLUMES, LATENCY TARGETS, OR "UNKNOWN"]
Reviewers and affected teams: [TEAMS]
Template to follow: [OUR TEMPLATE, OR "USE YOUR DEFAULT"]

Please:
1. Ask me up to three questions if something essential is missing, then continue and mark gaps as open questions.
2. Write the problem first: the situation today with a concrete example, and the cost of not acting.
3. Write checkable goals and explicit non-goals.
4. Describe two to four real options, always including "do nothing or the minimal change". For each: how it meets the goals, build cost, operating cost, risks, and what it makes harder later. Compare them in a table.
5. State the chosen option, the deciding trade-off, and what evidence would change the decision.
6. Detail the chosen design: components, main flow step by step, data model changes, API changes with backward compatibility, and failure modes for each dependency.
7. Briefly cover security and privacy, observability, performance and cost, accessibility and localisation. Write "not affected" with a reason where relevant.
8. Plan the rollout as deployable steps with flags, success signals and a rollback for each, and call out steps that cannot be rolled back.
9. List risks (likelihood, impact, mitigation) and open questions (who can answer, what it blocks).
10. Check that every goal maps to the design and every number is either from me or marked as an assumption.

Output a markdown document with: title, status, summary paragraph, Context, Goals, Non-goals, Options considered, Proposed design, Data changes, API changes, Cross-cutting concerns, Rollout and rollback, Testing, Risks, Open questions.

Do not state performance figures, service limits, costs or legal requirements as fact. Data protection rules vary by country and sector, so flag personal data handling for our privacy lead.
```
