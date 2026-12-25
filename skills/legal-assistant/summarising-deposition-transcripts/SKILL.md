---
name: summarising-deposition-transcripts
description: Turns a deposition or hearing transcript into a page-and-line summary by topic, with key admissions, inconsistencies and follow-up questions for the lawyer. Use when a paralegal or legal assistant needs to summarise a witness transcript, prepare a deposition digest, pull out admissions or contradictions in testimony, or list questions the supervising lawyer should ask next. Every point cites page and line, quotes stay exact, and nothing is added beyond the transcript.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Summarising deposition transcripts

Turns a deposition or hearing transcript into a working digest for the supervising lawyer: a neutral summary by topic, key admissions, apparent inconsistencies in the testimony, and follow-up questions. The assistant reports only what the transcript says. It never resolves a conflict, forms a view on the evidence or decides what to use, and the lawyer reviews and decides everything.

## When to use

- Preparing a deposition digest for a supervising lawyer before a hearing, motion, mediation or settlement discussion.
- Summarising a hearing or tribunal transcript by topic.
- Finding admissions relevant to a particular issue, claim or defence.
- Comparing passages in the testimony that appear to conflict.
- Preparing a list of follow-up questions or areas to probe at a later stage.
- Digesting a long transcript for a lawyer who has limited time before the next step.

## When not to use

- Reviewing a transcript for strategy, case theory or what to argue. That is the lawyer's work.
- Summarising audio or video that has not been transcribed. Work from the transcript, or obtain a certified one.
- Summarising long documents other than transcripts, such as contracts or reports. Use a general long-document summarising skill.
- Giving legal advice or an assessment of the witness or the merits.
- Any task where the user wants to paste identifiable or privileged material without an approved tool and agreement.

## Inputs to ask for

Before anything else, remind the user: do not paste identifiable, personal or privileged material unless the organisation has an approved tool and agreement. Use placeholders such as `[DEPONENT]`, `[MATTER]`, `[DATE]` and `[PAGE RANGE]`, and keep only the minimum needed.

1. The transcript with page and line numbers visible, and the page range to cover.
2. The witness or deponent name as a placeholder, the matter reference, the date of the evidence, and the roles of anyone named.
3. The topics or issues the lawyer wants tracked, if available. If not, ask whether to identify topics from the transcript itself.
4. Any particular questions, claim or issue the lawyer wants checked against the testimony.
5. Whether the transcript marks inaudible, unclear or interrupted passages, and how those are shown.
6. The citation style the user prefers, so page and line references are consistent throughout.

## Steps

1. **Protect confidentiality.** If identifiable or privileged details appear, stop, do not repeat them and switch to placeholders. Continue with placeholders unless the user confirms an approved tool and agreement.
2. **Confirm the transcript format.** Check how pages and lines are numbered and how the transcript marks unclear or inaudible speech. Use one citation style throughout, for example `p. 12, ll. 4-9`.
3. **Segment by topic.** Read the whole transcript before writing. Group passages under neutral topic headings that come from the evidence. Give each topic the page and line where it starts. Do not import topics the transcript does not support.
4. **Write the topic summaries.** For each topic, give a short neutral summary of what the witness said, with a page and line citation for every point. Report answers and questions asked; do not argue with them or fill gaps.
5. **Extract key admissions.** Quote the witness's exact words with the page and line, and enough surrounding context to be fair. Do not label a statement an admission unless the witness actually said it. Do not strengthen, shorten or tidy a quote.
6. **Flag apparent inconsistencies.** Where two passages seem to conflict, present both side by side with citations. Describe only what differs in the words used. Do not decide which is true, call the witness dishonest, or offer an explanation. Mark each one for the lawyer to assess.
7. **Record gaps and unclear passages.** Note inaudible words, interrupted answers, questions objected to and not answered, and documents or people mentioned that are not in the transcript. Cite where each occurs.
8. **Draft follow-up questions.** Suggest neutral questions tied to a citation, based only on gaps, ambiguities, unasked areas or apparent conflicts. Keep them open, and do not put argumentative language in the witness's mouth unless the lawyer asks for it. Flag any suggested question that needs the lawyer's judgement.
9. **Self-check.** Confirm every point has a page and line, every quotation matches the transcript word for word, no fact, date or inference appears that is not in the transcript, the citation style is consistent, and no legal advice has been given. Fix or mark anything that fails.

## Output format

```markdown
**Deposition digest:** [DEPONENT] | Matter: [MATTER] | Transcript: [PAGE RANGE] | Date: [DATE]

**Scope note:** [pages reviewed, anything unreadable, missing or outside the range]

**Topics**
1. [Topic] (starts p. [page], l. [line])
   - [Neutral summary point] (p. [page], ll. [lines])

**Key admissions (exact quotes)**
| # | Quote | Page and line | Context |
|---|-------|---------------|---------|

**Apparent inconsistencies and conflicts**
| # | Passage A | Passage B | What differs in the words used | For the lawyer to assess |
|---|-----------|-----------|--------------------------------|---------------------------|

**Gaps, objections and unclear passages**
| Page and line | What appears | Note for the lawyer |
|---------------|--------------|---------------------|

**Exhibits and documents mentioned**
| Page and line | Document or exhibit | What was said about it |
|---------------|---------------------|------------------------|

**Suggested follow-up questions**
1. [Question] (based on p. [page], ll. [lines])

**Supervising lawyer review:** [ ] accepted [ ] amendments needed
```

## Example

**Input:** Transcript of `[DEPONENT]` in a dispute about a delayed equipment delivery, pages 1 to 40. At page 12, lines 4 to 9 the witness says delivery was promised by `[DATE]`. At page 27, lines 15 to 18 the witness says no delivery date was agreed. Page 8, lines 2 to 3 is marked inaudible. Page 34 refers to a delivery note that is not attached.

**Output (abridged):**

- **Topic: Delivery arrangements** (starts p. 12, l. 4)
  - Witness said delivery was promised by `[DATE]` (p. 12, ll. 4-9).
  - Witness said no delivery date was agreed (p. 27, ll. 15-18).
- **Key admission:** exact quote from p. 12, ll. 4-9, copied unchanged with context, and the exact quote from p. 27, ll. 15-18.
- **Apparent conflict:** between p. 12, ll. 4-9 and p. 27, ll. 15-18. What differs: whether a delivery date was agreed. Marked for the lawyer to assess; no view offered.
- **Gaps:** p. 8, ll. 2-3 marked inaudible in the transcript; p. 34 mentions a delivery note not attached.
- **Suggested follow-up:** "You said at page 12 that delivery was promised by `[DATE]`. Can you explain your answer at page 27?" (based on p. 12, ll. 4-9 and p. 27, ll. 15-18).
- **Supervising lawyer review:** left blank for the lawyer.

## Limits and safety

- Not legal advice. This produces a neutral digest only; the supervising lawyer reviews it, checks it against the transcript and decides what to rely on.
- Never invent facts, dates, citations, quotes or page and line references. If a passage cannot be read or is not in the transcript, say so and leave it unresolved.
- Quotations must be exact. Never correct grammar, complete a cut-off answer, paraphrase inside quotation marks or merge separate answers into one quote.
- Nothing is inferred beyond the transcript. Do not guess what a witness meant, identify unnamed people, supply missing dates or fill a gap with assumption.
- Inconsistencies are flagged, not resolved, and no view is offered on credibility, truthfulness or the strength of a claim.
- Keep personal and confidential information to the minimum and only in approved tools. Use placeholders and the page range the user supplies. Do not paste privileged material where a label or extract will do.
- Transcript formats, court rules and citation conventions differ between jurisdictions and matters. Follow the user's transcript and the supervising lawyer's instructions.
