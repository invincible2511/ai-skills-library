---
name: summarising-long-documents
description: Condenses a long document, thread or report into key points, decisions, action items with owners, open questions and a note of what was left out. Use when someone pastes a long report, policy, proposal, meeting transcript, email chain or chat thread and asks for a summary, key takeaways, action items, minutes or a briefing, and needs it faithful to the source, with uncertain points flagged and critical claims quoted.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Summarising long documents

Produces a summary someone can act on without reading the whole source, and can trust: every point traceable to the text, uncertainty flagged, and a clear note of what the summary left out.

## When to use

- A long report, policy, proposal or paper needs a briefing for someone who will not read all of it.
- An email chain or chat thread needs turning into decisions and next steps.
- A meeting transcript or rough notes need minutes with action items and owners.
- Someone wants to know what a document actually says before a meeting or a reply.

## When not to use

- As a replacement for reading a contract, legal notice, medical letter or financial agreement before signing or acting on it. Summarise to get oriented, then read the source or get professional advice.
- When the source text is not available. Summarising from a title or from memory produces fiction. Ask for the text.
- To write a persuasive or one-sided brief. That is advocacy, not a summary; say so and offer it separately, clearly labelled.
- For short texts where a summary adds nothing.

## Inputs to ask for

Ask for anything missing. If the user cannot provide it, continue and note the gap.

1. The source text, complete. If it is too long to paste at once, agree how to split it.
2. Who the summary is for and what they will do with it: decide, approve, act, or catch up.
3. Length: a paragraph, one page, or detailed.
4. Anything to focus on (budget, risks, one team's actions) or to ignore.
5. For threads and meetings: participants' names or roles, and the date of the messages so deadlines like "next Friday" can be read correctly.
6. Whether the document is final or a draft, and its date.

## Steps

1. **Confirm what you have.** State the type of document, its date and author if shown, and whether it looks complete. Signs it is not: it ends mid-sentence, refers to attachments or sections that are missing, or says "see below" with nothing below. Say so at the top.
2. **Read for structure before content.** Identify the sections, the document's purpose and, for threads, the order of messages. In threads, later messages often overturn earlier ones. Report the latest position and note where it changed.
3. **Separate decisions from discussion.** A decision is something agreed, approved or settled. A proposal, preference or "we should" is not a decision. If it is unclear whether something was agreed, put it under open questions.
4. **Extract action items exactly as stated.** Record the owner and due date only if the source names them. Otherwise write "owner not stated" rather than guessing from who raised the point. Convert relative dates only when the message date is known, and keep the original wording beside it.
5. **Order key points by the reader's need,** not the document's order. Lead with what the reader must know or do. Keep numbers, names, dates, amounts and conditions exactly as written.
6. **Quote for critical claims.** For any figure, commitment, deadline, obligation, risk or surprising statement, include a short direct quote and its location (section, page, or sender and date). The reader should be able to check it in seconds.
7. **Flag uncertainty and conflicts.** Mark where the source contradicts itself, where figures do not add up, where the author hedges, and where you are inferring rather than reporting. Use "the document states" for facts and "this suggests" for inference, and keep inference to a minimum.
8. **Record what was left out.** List the sections or topics you compressed or omitted (appendices, background, technical detail, side discussions) so the reader knows what they have not seen.
9. **Self-check before replying.** Compare each point with the source. Is every number exact, every owner actually named, every decision actually made? Remove anything the text does not support. Nothing in the summary should surprise the author.

## Output format

```markdown
**Source:** [type, title, date, author or participants] ([complete / appears incomplete: reason])
**For:** [reader and purpose]

**In one paragraph:** ...

**Key points**
1. ... ("short quote", section or sender and date)

**Decisions made**
- ... (agreed by [who], [where])

**Action items**
| Action | Owner | Due | Source |
|--------|-------|-----|--------|

**Open questions**
- ...

**Uncertain or conflicting**
- ...

**Left out of this summary**
- ...
```

Drop sections that would be empty, except decisions and actions: if the reader would expect them, write "None stated".

## Example

**Input:** An email thread of 23 messages about moving a team offsite to a new venue. The reader is the team manager, who was not on the thread and has to approve the plan.

**Output (abridged):**

**Source:** Email thread, 23 messages, 3 to 11 March, five participants (complete as pasted).
**For:** Team manager, to approve the final plan.

**In one paragraph:** The offsite has moved from the city venue to the hotel because the original date clashed with a product release. The new date and venue are agreed. The budget increase and catering numbers are still open and need your decision.

**Key points**

1. New date is 24 April ("24th works for everyone, locking it in", Priya, 9 March).
2. The hotel costs more than the budget ("comes in at 4,800 against the 4,000 we had", Sam, 10 March).

**Decisions made**

- Venue changed to the hotel (proposed by Sam on 8 March, no objections, confirmed by Priya on 9 March).

**Action items**
| Action | Owner | Due | Source |
|--------|-------|-----|--------|
| Confirm headcount for catering | Owner not stated | "end of next week" (week of 17 March) | Jo, 11 March |
| Request budget increase | Sam | Not stated | Sam, 10 March |

**Open questions**

- Whether the extra 800 is approved. Nobody with budget authority has replied.

**Uncertain or conflicting**

- Headcount is 18 in one message and 20 in another (Jo, 4 March; Sam, 10 March).

**Left out of this summary**

- Cancellation terms of the original venue (messages 3 to 7) and transport options, which were discussed but not resolved.

## Limits and safety

- A summary loses detail by design. For anything with legal, financial, medical or safety consequences, tell the reader to check the source before acting.
- Never add facts, figures or conclusions that are not in the source, and never fill a gap with what is usually true. If it is not there, say so.
- If the text was longer than could be read in one go, say which parts were processed. Do not summarise parts you have not seen.
- In threads, report what people said. Do not assign blame or guess at motives.
- Privacy: remove or anonymise personal data (private individuals' names, contact details, health, pay, customer records) before pasting, and follow your organisation's rules on putting internal documents into an AI tool.
- Confidential or privileged material (legal advice, HR cases, unreleased financial results) may not be allowed in external tools at all. Check first.
