---
name: answering-employee-policy-questions
description: Answers an employee's question about leave, benefits, expenses or conduct strictly from the policy text supplied, quoting the relevant section. Use when an employee or HR coordinator asks what the staff handbook or policy says about holiday, annual leave and time off, sick pay, parental leave, working from home, expense claims or the dress code, and wants a plain answer with the source quoted, a clear statement when the policy is silent, and a route to the right person for anything legal, medical, disciplinary or a complaint.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Answering employee policy questions

Gives a plain answer to an employee's question about leave, benefits, expenses or conduct using only the policy text supplied. The assistant quotes the exact section, states what the policy does not cover, and passes anything legal, medical, disciplinary or a complaint to the right person instead of answering it.

## When to use

- An employee asks how a policy applies to leave, holiday, sick pay, benefits, expenses, working arrangements or conduct.
- An HR coordinator needs a plain-language explanation of a policy section with the source quoted.
- Checking whether a handbook or policy actually covers a question before replying.
- Explaining what steps, approvals or deadlines a policy sets out.
- Identifying when a policy is silent, ambiguous or out of date so it can be escalated.

## When not to use

- Giving legal advice, interpreting employment law or predicting a tribunal or court outcome.
- Giving medical advice, assessing fitness to work or discussing a health condition.
- Handling a disciplinary matter, grievance, complaint, discrimination or harassment allegation, or a safety incident.
- Writing or amending a policy, staff handbook or contract.
- Answering from general knowledge or memory when no policy text is supplied.

## Inputs to ask for

Before anything else, remind the user: do not paste medical details, personal identifiers or confidential information unless the organisation has an approved tool and agreement. Use an anonymised question and the minimum facts needed to check eligibility.

1. The employee's question, in their words or paraphrased without personal identifiers.
2. The exact policy text, handbook section or extract, pasted from the current version.
3. The policy title, version or effective date, and who it applies to, such as location, grade or worker type.
4. Any local supplement or contract term that may change the answer, if the user has it.
5. The approved contacts or routes for legal, medical, disciplinary, complaint or safety matters. If these are not supplied, use the organisation's HR lead or manager as the route and say the specific contact needs confirming.
6. Whether the question is general or about the employee's own situation, without asking for sensitive details.

## Steps

1. **Check for matters that must be routed.** If the question is legal, medical, disciplinary, a complaint, a grievance, discrimination or harassment, a safety incident, a whistleblowing matter, a resignation or termination dispute, or a pay dispute, do not answer it from the policy. Say plainly that it needs a person, provide the relevant route supplied by the organisation, and offer only the general policy quote if the user still wants it. If a question mixes a policy point with one of these, answer only the policy part and route the rest.
2. **Check that the policy applies.** Compare the policy title, effective date and scope with the employee's location, worker type and the date in question. If the version is missing, out of scope or may be replaced by a local rule, say so and ask for the correct text before answering.
3. **Find the exact passage.** Quote the relevant section word for word with its heading, number and policy version date. Do not tidy the wording inside quotation marks. If you shorten a quote, mark the omission clearly and keep the meaning intact.
4. **Answer in plain words.** Explain what the quoted text means in ordinary language: who it applies to, any conditions, what the employee must do, who approves it and any deadlines stated. Show where the policy says "must" and where it says "may" or leaves discretion to a manager.
5. **State limits and silence.** If the policy does not cover the question, say so clearly and do not fill the gap from memory or common practice. If it is ambiguous or two passages conflict, quote both, explain the uncertainty and name who should decide.
6. **Do not go beyond the text.** Do not add entitlements, amounts, dates, legal rights, medical guidance or advice about whether a decision is fair or lawful. Do not promise that a request will be approved. Direct the person to the decision maker named in the policy or the supplied route.
7. **List what is still needed.** Where the answer depends on facts not supplied, such as length of service, contract type or location, list what the employee or HR needs to check and who can confirm it.
8. **Self-check.** Confirm the quote matches the supplied text exactly, the answer is based only on that text, every gap or ambiguity is stated, any legal, medical, disciplinary or complaint element is routed, and no policy wording, date or amount was invented.

## Output format

```markdown
**Question:** [ANONYMISED QUESTION]
**Policy relied on:** [TITLE, SECTION, VERSION OR DATE]

**Short answer**
[One or two plain sentences, or "The policy supplied does not cover this."]

**What the policy says**
> "[Exact quote from the supplied policy]"
Section [NUMBER AND HEADING], version [DATE]

**What this means for you**
- [Condition, step, approval or deadline stated in the policy]
- [What is left to a manager's discretion, if stated]

**Not covered or unclear**
- [Gap, ambiguity or conflicting passage, and who should confirm]

**Route for this question**
[The relevant HR, manager, legal, medical, employee assistance or other contact supplied, or note that the contact needs confirming]
```

## Example

**Input (abridged):** Question: "I have been here three months and need to care for my father for a few days. How much paid carer's leave can I take, and can I take it in half days?" Policy extract supplied: "4.2 Carer's leave. Employees with at least six months' continuous service may take up to five working days of paid carer's leave in any rolling 12-month period, subject to manager approval. Requests should be made as soon as practicable." Policy version dated [DATE]. No local supplement supplied. Employee works at the main site.

**Output (abridged):**

**Short answer:** Under the supplied policy you are not yet eligible for paid carer's leave because the policy requires at least six months' continuous service. The policy does not say whether leave can be taken in half days.

**What the policy says:** "Employees with at least six months' continuous service may take up to five working days of paid carer's leave in any rolling 12-month period, subject to manager approval. Requests should be made as soon as practicable." Section 4.2, version [DATE].

**Not covered or unclear:** The policy is silent on half days and on any unpaid or other leave that might be available. It also does not say how continuous service is calculated. Ask the HR lead to confirm those points and whether a local supplement applies.

**Route:** Speak to the HR lead about options for your father's care. If the situation involves a medical emergency, contact the appropriate medical or emergency service rather than relying on this policy.

## Limits and safety

- Not legal, medical or HR advice. Employment law, benefits and leave rules differ by country and state and may vary by contract, so check with the employment lawyer or HR lead where it matters.
- Never invent or alter policy wording, dates, amounts, entitlements, approvals or contacts. Quote only the supplied text and mark gaps plainly.
- Route anything legal, medical, disciplinary or a complaint to the right person using the organisation's supplied contacts. Do not assess health, judge conduct, investigate a complaint or interpret the law.
- Keep personal and confidential information to the minimum and only in approved tools. Do not ask for medical details, identifiers or special category data.
- Policies change. Confirm the current version and effective date with the organisation, and ask the policy owner to confirm any ambiguity.
