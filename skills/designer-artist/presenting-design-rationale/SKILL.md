---
name: presenting-design-rationale
description: Prepares how to present a design to stakeholders, covering the problem, constraints, options explored, trade-offs, likely objections and feedback wanted. Use when a designer has a design review, client presentation, sign-off meeting or stakeholder walkthrough coming up and needs to explain design decisions, structure a talk track or deck, defend a direction, or prepare answers to pushback such as "can we make the logo bigger" or "I just don't like the colour".
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Presenting design rationale

Prepares a designer to walk stakeholders through a design so the conversation stays on whether it solves the problem, not on first impressions. The output is a talk track with timings, an objection plan and the specific feedback to ask for.

## When to use

- A client presentation, design review or sign-off meeting is coming up.
- Previous reviews turned into a list of personal preferences and the designer wants more useful feedback.
- A designer needs to explain why they chose one direction over others.
- A design has to be presented asynchronously (a recorded walkthrough or written document) and must stand on its own.

## When not to use

- To win an argument at any cost. If the feedback reveals a real problem, the design should change.
- To present research or data the team does not have. Rationale without evidence is still useful, but it must be labelled as judgement.
- For a general portfolio or case study for job applications. That has a different audience and purpose.

## Inputs to ask for

Ask for anything missing before building the talk track.

1. The design: what it is, its stage, and what will be shown (screens, prototype, boards, mockups).
2. The problem and objective as agreed in the brief, ideally in the client's own words.
3. Who will attend, who makes the decision, and what each person cares about (cost, brand, risk, sales, timeline, their own team's work).
4. Format and time: live or recorded, in person or remote, how many minutes.
5. Constraints that shaped the design: budget, technology, brand rules, legal or accessibility requirements, content.
6. Alternatives explored and why they were set aside.
7. Evidence available: research findings, test results, analytics, feedback. Say clearly if there is none.
8. The decision the designer needs from this meeting.

## Steps

1. **Decide the ask first.** Write the decision needed in one sentence: "approve direction B to move into detailed design", "choose between A and B", "feedback on navigation only". It opens and closes the presentation.
2. **Map the room.** For each attendee, note what they care about and the question they are most likely to ask. The decision maker's concerns shape the order of the talk.
3. **Open with the problem, not the design.** Restate the objective and audience agreed in the brief, in the client's words. Showing the work before the problem invites people to judge it on taste.
4. **Show the constraints.** One slide or a short list. Constraints explain decisions that would otherwise look arbitrary, and they remind people what cannot change.
5. **Show the real alternatives briefly.** Two or three directions that were genuinely considered, each with the reason it was set aside. This pre-empts "did you try..." and shows the choice was deliberate. Do not invent straw men to make the chosen one look better.
6. **Walk through the design as a scenario.** Follow the audience through a realistic task or moment, not a tour of the canvas. At each key decision, give the reason and its source: evidence (research, testing, data the user has), a principle (legibility, consistency, accessibility), or a constraint. Label judgement as judgement.
7. **State the trade-offs plainly.** What this design gives up, why it is worth it, and how the risk will be checked (a test, a pilot, a review after launch). Naming the weakness first builds trust and prevents it being "discovered" in the meeting.
8. **Prepare for objections.** List the likely ones per stakeholder. For each, plan to: acknowledge it, ask what concern sits behind it ("what would a bigger logo achieve for you?"), answer with the goal or evidence, and offer a way forward (a variation, a test, a later phase). Include the common ones: make it bigger or brighter, I don't like the colour, a competitor does it differently, can we also add.
9. **Direct the feedback.** Prepare three or four specific questions tied to the goal. Ask people to describe problems rather than prescribe fixes. Agree who consolidates feedback and when the decision will be made.
10. **Budget the time.** Allocate minutes per section and leave at least a third of the meeting for discussion. For async presentations, put the ask and the questions at the top.
11. **Plan the follow-up.** A short written note after the meeting: decisions made, open questions, owners and dates.
12. **Self-check.** Could the decision maker repeat the ask and the main reason for the design in one sentence each? Is every claimed finding backed by evidence the user actually has?

## Output format

```markdown
**The ask:** one sentence
**Room:** person, role, what they care about, likely question

**Talk track** (total [N] minutes)
| Minutes | Section | What to show | What to say (key points) |
|-----|---------|--------------|--------------------------|
| 0 to 2 | Ask and objective | ... | ... |

**Decisions and reasons:** decision, reason, source (evidence, principle, constraint, judgement)
**Trade-offs:** gives up ..., because ..., checked by ...

| Likely objection | From | Concern behind it | Response | Way forward |
|------------------|------|-------------------|----------|-------------|

**Feedback questions:** 1. ... 2. ... 3. ...
**Follow-up note:** decisions, open questions, owners, dates
```

## Example

**Input:** Redesigned checkout for an online plant shop, presented to the owner (decides), the marketing lead and the developer. 30 minutes, remote. Goal from the brief: fewer people abandoning checkout. Evidence: five moderated test sessions on the old checkout; three participants missed the delivery date field. Constraint: must use the existing payment provider's form. New design is a single page with delivery date first. Alternative explored: a three-step checkout.

**Output (abridged):**

**The ask:** Approve the single-page checkout to move into build, with delivery date first.

**Talk track** (30 minutes)
| Minutes | Section | What to show | What to say |
|-----|---------|--------------|-------------|
| 0 to 2 | Ask and objective | One slide | Fewer abandoned checkouts; decision needed today |
| 2 to 5 | What we saw | Test clips or quotes | Three of five participants missed the delivery date |
| 5 to 8 | Constraints and alternatives | Three-step version | Set aside: payment form cannot be split across steps |
| 8 to 18 | Walkthrough | Prototype, ordering a gift | Date first because plants are often gifts with a deadline |
| 18 to 30 | Questions and decision | Feedback questions | |

**Trade-offs:** A longer single page on phones. Checked by testing the prototype with five more people before build.

| Likely objection | From | Concern behind it | Response | Way forward |
|------------------|------|-------------------|----------|-------------|
| "Can we add a newsletter sign-up here?" | Marketing lead | Growing the mailing list | Every extra field competes with finishing the order | Offer sign-up on the confirmation page |

**Feedback questions:** 1. Does the order of steps match how your customers buy? 2. Is anything missing that orders need? 3. Can the developer confirm the payment form fits this layout?

## Limits and safety

- Never invent research findings, quotes, metrics or test results to strengthen a case. If there is no evidence, say the reasoning is judgement and propose how to test it.
- Credit collaborators and sources. If the deck includes other people's work, images or references, credit them and check permission before showing them outside the team.
- Respect originality: do not justify a design by saying it copies a living artist or another brand, and do not present copyrighted material without permission or a licence.
- Some trade-offs touch legal or accessibility requirements that vary by country and sector. Flag them for the right specialist rather than settling them in the meeting.
- Do not paste confidential client strategy, unreleased financials or personal data from research participants into the assistant. Anonymise participants and summarise findings.
