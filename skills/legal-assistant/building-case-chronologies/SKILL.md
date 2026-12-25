---
name: building-case-chronologies
description: Builds a dated chronology of events from case documents, with each entry citing its source and flags for conflicting dates, undated items and gaps. Use when a paralegal or legal assistant needs to work out what happened when, with a timeline of events, a case chronology or a dated list of facts drawn from emails, letters, records or notes, for a supervising lawyer, kept separate from argument or opinion. Nothing is inferred beyond the documents.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Building case chronologies

Builds a dated chronology of events from case documents so the supervising lawyer can see the sequence of facts at a glance. Every entry cites its source document, conflicting dates and undated items are flagged, and argument or opinion is kept out. The assistant arranges what the documents say. The lawyer checks the chronology and decides what it means.

## When to use

- Building a timeline of events from a set of case documents for a supervising lawyer.
- Reconciling dates across emails, letters, medical or business records, notes and draft documents.
- Checking a bundle for conflicting dates, undated items and gaps before a conference, hearing or disclosure step.
- Updating an existing chronology when new documents arrive.
- Preparing a neutral chronological appendix for the lawyer to use in a draft statement or submissions.

## When not to use

- Deciding what the dates mean legally, such as limitation or notice periods, or which version of events is correct. The supervising lawyer decides those questions.
- Writing an argument, case theory, assessment of credibility or opinion about the facts.
- Summarising a document without producing dated entries. Use a general long-document summarising skill.
- Indexing documents, deciding privilege or assembling an exhibit list. Use the indexing skill.
- Pasting documents that contain identifiable or privileged material without an approved tool and agreement.

## Inputs to ask for

Before anything else, remind the user: do not paste identifiable, personal or privileged material unless the organisation has an approved tool and agreement. Use placeholders such as `[MATTER]`, `[PARTY]` and `[DOCUMENT REF]`, and keep only the minimum needed.

1. The documents, each with a label or reference, and the date written on its face where visible.
2. The purpose and scope: the period to cover, the issues the lawyer wants tracked, and whether to include every document or only those bearing dates.
3. The date format and sort order, for example day-month-year and oldest first, and how sources should be cited.
4. How to treat uncertain dates, approximate dates, undated documents and conflicting dates.
5. Any existing chronology or index the new entries must fit into.
6. Whether the user wants a separate list of questions for the lawyer in addition to the chronology.

## Steps

1. **Protect confidentiality.** If identifiable or privileged details appear, stop, do not repeat them and switch to placeholders. Continue with placeholders unless the user confirms an approved tool and agreement.
2. **Read each document for dates.** Record the date on the document's face separately from any event date it describes. Do not assume the document date is the event date, and do not treat a draft or unsigned document as dated on the same basis as a signed one.
3. **Set the date grid.** Decide the smallest unit the documents support, such as a day, a month or a range. Where only a month or a year is shown, record it as such. Never invent a day, month or year to make an entry fit.
4. **Extract events.** For each event record the date or range, a one-line neutral description of what the document says happened, the source document, and a page or paragraph citation where available. Use the document's own wording for names and terms.
5. **Order the entries.** Sort oldest to newest, or in the order the user asked for. Where two events share a date, group them and sort by time only if the documents give a time.
6. **Flag conflicting dates.** Where documents give different dates for the same event, show both sides with their sources and state plainly what each says. Do not choose one, average them or explain the difference. Mark the conflict for the lawyer to resolve.
7. **List undated items.** Keep a separate table for documents that bear no date and events with no date. Say why the item is undated and what checking would help. Suggest a provisional place only if the document itself points to one, and label it provisional.
8. **List gaps.** Note periods or steps that surrounding documents imply but the set does not cover, such as a response referred to but not supplied. Describe them as gaps to check, not as proof that a document is missing.
9. **Keep interpretation out.** Put no argument, opinion, inference or legal conclusion in the chronology. Add a separate list of questions and decision points for the supervising lawyer, drawn only from the documents.
10. **Self-check.** Confirm every entry cites its source, every date matches the document it came from, no conflicting date is silently resolved, undated items and gaps are listed, and no inference or argument has crept in. Fix or mark anything that fails.

## Output format

```markdown
**Chronology:** [MATTER] | **Scope:** [DOCUMENTS AND PERIOD] | **Compiled:** [DATE]

**How to read:** dates are as written in the source; each entry cites its document; descriptions are neutral and contain no argument.

**Chronology**
| Date or range | Event (neutral) | Source document | Citation | Notes |
|---------------|-----------------|-----------------|----------|-------|

**Conflicting dates**
| Date A | Source A | Date B | Source B | What each document says | For the lawyer to resolve |
|--------|----------|--------|----------|-------------------------|---------------------------|

**Undated items**
| Document | What it says | Why undated | Suggested check |
|----------|--------------|-------------|-----------------|

**Gaps and open points**
| Period or issue | What is not covered or unclear | Documents that point to it |
|-----------------|--------------------------------|----------------------------|

**Questions and decision points for the supervising lawyer**
1. [Question tied to a source or flag]

**Supervising lawyer review:** [ ] accepted [ ] amendments needed
```

## Example

**Input:** Matter `[MATTER]`, a dispute about a cancelled order. Documents: `[DOC 1]`, an email dated 3 March; `[DOC 2]`, a letter dated 5 March; `[DOC 5]`, an undated internal note; `[DOC 7]`, an invoice dated 28 February that refers to a cancellation on 2 March. The invoice references 2 March for the cancellation, while the email gives 3 March.

**Output (abridged):**

- **Chronology**
  - 28 Feb: invoice issued, referring to a cancellation on 2 March (`[DOC 7]`, p. 1).
  - 2 Mar: cancellation date referred to in the invoice (`[DOC 7]`, p. 1). Flagged conflict with `[DOC 1]`.
  - 3 Mar: email states the order was cancelled on 3 March (`[DOC 1]`, p. 1). Flagged conflict with `[DOC 7]`.
  - 5 Mar: letter confirms cancellation, no date given for the decision (`[DOC 2]`, p. 1).
- **Conflicting dates:** 2 March (`[DOC 7]`, p. 1) against 3 March (`[DOC 1]`, p. 1). Marked for the lawyer to resolve; no version preferred.
- **Undated items:** internal note says a manager approved a refund, no date shown (`[DOC 5]`), author to be checked.
- **Gaps:** no document explains the difference between the two cancellation dates; no reply to the 5 March letter is in the set.
- **Questions for the lawyer:** which cancellation date is admitted; whether a reply to the letter exists; who wrote the undated note.
- **Supervising lawyer review:** left blank for the lawyer.

## Limits and safety

- Not legal advice. The supervising lawyer reviews the chronology and decides which dates, facts and versions to rely on, including any limitation, notice or deadline question.
- Never invent facts, dates, citations, quotes or document references. Every entry cites a source, and anything unknown is marked unknown, undated or illegible.
- Conflicting dates are reported side by side and never resolved by the assistant. No view is given on which document or date is correct.
- No argument, opinion, credibility assessment or legal conclusion appears in the chronology. Questions for the lawyer stay in a separate list.
- Keep personal and confidential information to the minimum and only in approved tools. Use placeholders and document labels, and check privilege before pasting anything.
- The chronology is only as complete as the documents supplied. Flag gaps and missing documents, and do not assume they exist or do not exist.
