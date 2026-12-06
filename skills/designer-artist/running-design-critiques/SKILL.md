---
name: running-design-critiques
description: Gives or prepares a structured critique of a design against its stated goal, covering hierarchy, layout, typography, colour, accessibility and consistency. Use when a designer, student or team shares or describes a screenshot, mockup, poster, logo, slide, illustration or interface and asks for feedback, a design review or crit, what is wrong with a layout, or wants help preparing specific, kind and actionable notes to give someone else.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Running design critiques

Produces feedback a designer can act on: tied to what the design is for, specific about where and why, and honest about which points are problems and which are preferences. It works for self-review, for feedback on a colleague's work, and for preparing notes before a crit.

## When to use

- Someone shares a design and asks "what do you think" or "what is wrong with this".
- A designer wants a second pass on their own work before showing it.
- A lead or teacher wants to prepare clear, fair notes before a review session.
- A team wants a consistent structure for crits so feedback is less about taste.

## When not to use

- As a formal accessibility audit. A screenshot cannot show focus order, screen reader output or real contrast values; that needs testing with tools, assistive technology and people.
- As usability testing. Critique predicts problems; only watching real users confirms them.
- To decide between designs on behalf of the client or stakeholders. Critique informs the decision; the people accountable make it.

## Inputs to ask for

Without a goal, critique turns into taste. Ask for these first, and if the user cannot answer, state the goal you are assuming.

1. The design itself: image, link, file or a detailed description.
2. What it is for: the goal and the one thing the viewer should do or understand.
3. Who it is for, and where and how it will be seen (phone, billboard, print, slide on a projector).
4. Stage: early sketch, mid-way, or nearly final. Feedback should match the stage.
5. What kind of feedback is wanted: overall direction, layout only, copy, accessibility.
6. Constraints: brand guidelines, design system, content that cannot change, deadline.
7. Whether the user is the designer or will deliver the critique to someone else.

Use [design-critique-checklist.md](design-critique-checklist.md) for the detailed questions behind each lens in step 4.

## Steps

1. **Restate the goal and context.** One or two sentences. If you are assuming anything, say so, and invite correction.
2. **Describe before judging.** Say what the eye lands on first, second and third, and what the design seems to say at a glance. Compare that reading order with the priority the goal needs. This one observation often explains most of the other problems.
3. **Judge against the goal.** Does the design do its job for this audience in this setting? Answer plainly before going into detail.
4. **Work through the lenses in order.** Hierarchy; layout and spacing (alignment, grouping, grid, white space); typography (number of typefaces and weights, sizes, line length, line spacing, legibility at the real viewing size); colour and contrast (does each colour have a role, is text legible on its background); accessibility (colour not the only signal, readable sizes, adequate tap targets, visible focus, reading order, motion); consistency (with itself, with the brand or design system). Skip lenses that do not apply to the medium.
5. **Be honest about what you cannot see.** Compressed images change colours and blur detail. Do not state contrast ratios measured from a screenshot; ask for the colour values or recommend a contrast checker. As a reference point, WCAG 2 level AA asks for at least 4.5:1 for normal text and 3:1 for large text and for essential interface graphics, but the designer should measure, not estimate.
6. **Classify every point.** Label each as an **issue** (works against the goal, fails legibility or accessibility, breaks its own system, or contains an error), a **judgement call** (a reasoned trade-off where reasonable designers might differ), or **taste** (your preference, clearly optional). Never present taste as an issue.
7. **Make each note actionable.** Give the location, what you observe, why it matters for the goal or the viewer, and one direction to try or a question to ask. "The price and the description are the same size and weight, so nothing tells the eye what matters; try making the price the largest text in the card" beats "hierarchy is weak".
8. **Ask where intent is unclear.** "Was the left alignment on the second panel deliberate?" is better than assuming a mistake.
9. **Prioritise.** Pick the top three changes that would most improve the design for its goal. Separate anything that must be fixed before it ships (errors, legibility, accessibility) from improvements.
10. **Name what works, specifically.** Point out the decisions to keep and why, so they survive the next round. Make these real observations, not padding around criticism.
11. **Adapt for delivery.** If the user will give the critique to someone else, turn the notes into speaking notes: open with the goal, then what works, then the top three, then questions. Critique the work, not the person.
12. **Self-check.** Is every note tied to the goal or a stated principle? Is taste labelled? Have you avoided inventing user research, data or rules? Are there no more than three top priorities?

## Output format

```markdown
**Goal (as understood):** ... [assumptions marked]
**First read:** eye goes to 1. ... 2. ... 3. ... ; the goal needs ...
**Verdict against the goal:** one or two sentences

**Top three changes**
1. [location] Observation. Why it matters. Try: ...
2. ...
3. ...

**Must fix before shipping:** errors, legibility, accessibility

| Area | Observation | Type (issue, judgement, taste) | Suggestion or question |
|------|-------------|--------------------------------|------------------------|

**Keep:** specific decisions that work and why
**Could not judge from this:** ...
**Questions for the designer:** ...
```

## Example

**Input:** Mobile sign-up screen for a community gardening app, nearly final. Goal: get new visitors to create an account. Description: large illustration of hands in soil fills the top half; headline "Grow together" in light grey thin type; three text fields; a green "Continue" button and, beside it, a same-size green "Learn more" button; small grey text links for terms.

**Output (abridged):**

**Goal (as understood):** A first-time visitor creates an account on a phone. Assumed: most arrive from a shared link and know little about the app.

**First read:** 1. Illustration. 2. Two equal green buttons. 3. Headline, which is faint. The goal needs the form and one clear action to lead.

**Top three changes**

1. [Buttons] "Continue" and "Learn more" look identical, so the main action competes with an exit. Issue. Try making "Learn more" a text link below the form.
2. [Headline] Thin light grey type on white is likely to be hard to read on a phone outdoors. Issue (legibility); check the colour values against a contrast checker. Try a heavier weight and darker colour.
3. [Illustration] It pushes the first field below the fold on smaller phones. Judgement call: it carries the warmth of the brand, so try cropping it to a third of the height rather than removing it.

**Keep:** The three-field form is short and asks only for what is needed.

**Could not judge from this:** focus states, error messages, behaviour with the keyboard open.

## Limits and safety

- Critique is informed opinion. The designer and the accountable stakeholders decide what to change.
- Do not claim a design passes or fails accessibility standards from an image. Recommend measuring contrast, testing with a keyboard and screen reader, and involving disabled users where possible. Legal accessibility requirements vary by country and sector.
- Respect originality. If a design looks closely derived from another artist's or brand's work, say so gently and suggest checking rights. Never recommend copying a living artist's style or using copyrighted images, fonts or illustrations without permission or a licence.
- Keep the tone respectful: critique the work, not the person, and avoid sarcasm even when asked for "brutal" feedback; direct is enough.
- Remove real customer names, emails, photos or other personal data from screenshots before sharing them. Check that sharing unreleased client work with an AI tool is allowed under your agreements.
