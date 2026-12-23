---
name: planning-user-interviews
description: Writes a user interview plan and discussion guide with learning goals, a screener, open questions about past behaviour, probes and consent notes. Use when a product manager, designer, founder or researcher is about to talk to customers or users, for discovery calls, research sessions or problem validation, and needs questions to ask, an interview guide or script, or screener questions, or wants their draft questions checked so they are not leading, hypothetical or asking people to design the product.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Planning user interviews

Produces a short research plan and a timed discussion guide that gets people talking about what they actually did, not what they think they might do. It also reviews the user's own draft questions and rewrites any that are leading or hypothetical.

## When to use

- Preparing discovery or problem interviews before deciding what to build.
- Talking to customers who churned, struggled or switched, to understand why.
- Reviewing a draft interview script that someone else wrote.
- Recruiting participants and needing screener questions.

## When not to use

- For usability testing of a prototype with tasks. That needs a task-based test plan, although the consent and recruiting parts here still apply.
- For measuring how many people feel a certain way. Use a survey with a suitable sample.
- For research with children, patients, people in crisis or other vulnerable groups, or on sensitive topics such as health, money trouble or abuse, without ethics review and an experienced researcher.
- To sell or to validate a decision already made. People are polite in interviews; asking them to approve an idea produces false confidence.

## Inputs to ask for

1. The decision this research will inform, and by when.
2. What the team already knows or believes, including assumptions they are nervous about.
3. Who they want to talk to, and how they will reach them (customer list, panel, community).
4. Session format: remote or in person, length, who will interview and who will take notes.
5. Any draft questions they already have.
6. Organisation rules on recording, consent, incentives and data storage, if known.

## Steps

1. **Start from the decision.** Turn the decision into three to five learning goals phrased as questions about behaviour and context ("How do freelance bookkeepers collect receipts today, and where does it break down?"). Push back on goals that ask whether people would use a specific solution; reframe them around the problem.
2. **Define participants by behaviour.** Recruit on what people have done and how recently (for example "ran payroll themselves in the last month"), not on demographics alone. Add exclusions: employees, people working for competitors, people interviewed recently, and anyone the team knows personally. Include non-users or people who left where relevant. For numbers, say that a handful per segment is common for discovery and that the team should stop when new sessions stop adding new themes; it is not a statistical sample.
3. **Write the screener.** Short multiple-choice questions about behaviour, with options that do not reveal the wanted answer and an option that disqualifies. Add one open question to check the person can describe their experience. Never put the target answer first or alone.
4. **Plan consent and logistics.** Recording only with explicit consent, asked in advance and confirmed at the start. The consent note says the purpose, what is recorded, who will see it, how long it is kept, and that the participant can skip questions, stop at any time and withdraw. Do not promise anonymity the team cannot deliver. Rules on consent, recording, data storage and incentives vary by country and organisation; tell the user to check with their privacy or legal contact.
5. **Draft the guide in timed sections.** Introduction (purpose, no right or wrong answers, we are not testing you, consent confirmed), warm-up (role and context, easy questions), core (the last specific time they did the thing, walked through step by step), reflection (what was hardest, what they tried, what they wish were different), wrap-up (anything we did not ask, who else to talk to, thanks and incentive).
6. **Apply the question rules.** Open questions (how, what, tell me about), anchored on a specific past event, one idea per question, neutral wording. Avoid hypotheticals ("would you"), predictions, yes or no questions, double questions, describing the team's idea before the core section ends, and asking what people would pay. Check every draft question the user supplied against [leading-question-checklist.md](leading-question-checklist.md) and rewrite those that fail.
7. **Add probes.** Under each core question, list two or three follow-ups: "What happened next?", "How did you handle that?", "What did you try before that?", "Can you show me?", "What made that important?". Remind the interviewer that a pause often gets more than another question.
8. **Mark must-ask and optional.** So the interviewer can follow the conversation and still cover each learning goal.
9. **Plan notes and debrief.** A note template that separates what the person said or did from the note-taker's interpretation, with verbatim quotes marked. A ten-minute debrief straight after each session.
10. **Self-check.** Every must-ask question maps to a learning goal; no must-ask question is leading or hypothetical; the sections add up to the session length with a few minutes spare; consent is covered.

## Output format

```markdown
# Research plan: [topic]
Decision this informs: ... | Needed by: ...
Learning goals: 1. ... 2. ... 3. ...
Participants: [criteria] | Exclusions: [...] | Segments: [...]
Screener: [questions with options; mark qualifying and disqualifying answers]
Logistics: [format, length, roles, recording, incentive]
Consent note: [plain-language text]

# Discussion guide ([length] minutes)
## Introduction (x min) [script]
## Warm-up (x min) [questions]
## Core (x min)
Q1 [must] ... (goal 1) | Probes: ...
## Reflection (x min)
## Wrap-up (x min)

# Questions flagged in your draft
| Original | Problem | Rewrite |
|----------|---------|---------|

# Note template
| Time | What they said or did (verbatim in quotes) | Our interpretation | Goal |
```

## Example

**Input:** A team building a tool for freelance bookkeepers wants to know whether to build automatic receipt reminders. Draft questions include "Would you use an app that automatically chases clients for receipts?" and "How frustrating is it when clients send receipts late?"

**Output (abridged):**

Learning goals: 1. How do bookkeepers collect receipts from clients today? 2. Where does collection stall, and what does it cost them? 3. What have they tried to fix it?

Participants: freelance bookkeepers who closed at least one client's month or quarter in the last two months. Exclude anyone who has used the team's beta.

| Original | Problem | Rewrite |
|----------|---------|---------|
| Would you use an app that automatically chases clients for receipts? | Hypothetical, pitches the solution, invites a polite yes | Tell me about the last time you needed receipts from a client to finish their books. What happened? |
| How frustrating is it when clients send receipts late? | Assumes it is frustrating and that it happens | Walk me through what you do when receipts are missing at month end. |

Core Q1 [must]: "Think about the last client you closed. How did their receipts reach you?" Probes: "What happened next?", "What did you do about the ones that were missing?", "How long did that take?"

## Limits and safety

- Interviews show how people behave and why. They do not show how common a behaviour is or predict what people will buy.
- This plan is not an ethics review. Research with vulnerable people or on sensitive topics needs proper review and experienced researchers.
- Consent, recording, data retention and incentive rules vary by country and organisation. Check them locally; do not treat the consent note here as legally sufficient.
- Do not paste participant names, contact details or identifiable transcripts into an assistant. Use participant codes and remove identifying details first, and follow your organisation's policy on research data and AI tools.
