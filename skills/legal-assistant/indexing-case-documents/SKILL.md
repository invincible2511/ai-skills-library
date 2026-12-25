---
name: indexing-case-documents
description: Organises case documents into an index or exhibit list with number, date, type, author, recipient and a short neutral description. Use when a paralegal or legal assistant needs a numbered list of the documents themselves, such as a document index, bundle index, exhibit list or discovery list, and must find duplicates and missing attachments and flag documents that may be privileged for the supervising lawyer to decide.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Indexing case documents

Organises a set of case documents into a clear, numbered index or exhibit list, with a short neutral description of each document. It also finds possible duplicates and missing attachments, and flags documents that may be privileged or confidential for the supervising lawyer to decide. The assistant never decides privilege itself and never alters or deletes an original.

## When to use

- Indexing a bundle of case documents or disclosure documents into a numbered list.
- Preparing an exhibit list for a hearing, bundle or trial.
- Checking a set of documents for duplicates, versions or missing attachments.
- Finding documents referred to in the set but not supplied.
- Flagging documents that may be legally privileged or confidential for the supervising lawyer to decide.
- Tidying an existing index or exhibit list before it goes to the lawyer or is exchanged.

## When not to use

- Deciding whether a document is privileged, confidential, relevant or must be disclosed. Only the supervising lawyer decides.
- Redacting, editing, summarising or paraphrasing the contents of documents.
- Deciding which documents help or harm the case.
- Building a chronology of events from documents. Use the chronology skill.
- Summarising a transcript by topic. Use the transcript summarising skill.
- Working with identifiable or privileged documents in tools the organisation has not approved.

## Inputs to ask for

Before anything else, remind the user: do not paste identifiable, personal or privileged material unless the organisation has an approved tool and agreement. Use placeholders such as `[MATTER]`, `[DOCUMENT REF]`, `[AUTHOR]` and `[DATE]`, and keep only the minimum needed. Where a label or short extract will do, ask for that instead of the full document.

1. The document set: file names or labels, page counts, cover sheets and any existing index.
2. The purpose of the index: bundle index, exhibit list, discovery list or internal filing index, and the numbering start and format.
3. The date format and sort order, for example chronological, by author or by document type, and the fields required: number, date, type, author, recipient, description, pages and notes.
4. Any naming, numbering or exhibit conventions the matter or tribunal requires, and whether page counts are needed.
5. The marker or wording the lawyer wants for possible privilege, and any organisation rule about handling it.
6. Whether the user wants a separate list of items to check, such as illegible dates or missing pages.

## Steps

1. **Protect confidentiality.** If identifiable or privileged details appear, stop, do not repeat them and switch to placeholders. Work from labels and short neutral descriptions where possible. Continue with placeholders unless the user confirms an approved tool and agreement.
2. **Describe each document neutrally.** For every document record only what it shows: date as written or undated, type (letter, email, invoice, note, report, schedule, photograph, order, draft or agreement), author, recipient, and a short one-line description. Descriptions contain no legal characterisation, no view on importance, credibility or merit, and no argument.
3. **Number and order the documents.** Follow the user's numbering and sort order. Mark provisional numbers clearly where the final numbering is not yet set. Keep numbers stable and note any renumbering if duplicates are removed later.
4. **Find possible duplicates and versions.** Compare documents on content and metadata. Distinguish exact copies from different versions, such as a draft and a signed copy. List each as a possible duplicate or version with the documents compared and why. Never delete or merge documents; the lawyer or user confirms what is a duplicate.
5. **Find missing attachments and referred documents.** Where a document says something is attached or refers to an enclosure, an earlier or later document, or another item not in the set, list it as missing from the supplied set. Cite the document that refers to it. Do not assume it exists or does not exist.
6. **Flag possible privilege or confidentiality.** Where a document appears to be a communication with a lawyer, a record of legal advice, prepared for litigation, or marked privileged or confidential, list it as possible privilege for the lawyer to decide, with a short reason based on what the document shows. Never decide privilege, never remove a document from the index and never mark a document as not privileged. When in doubt, flag it.
7. **List items to check.** Note illegible or missing dates, unknown authors or recipients, missing pages, cropped scans and inconsistent references. Say what needs checking and who should check it.
8. **Keep a count.** Check that the number of entries matches the documents supplied, allowing for items listed as possible duplicates, and state any difference.
9. **Self-check.** Confirm every document is listed once unless flagged as a possible duplicate or version, every entry has the required fields, descriptions are short and neutral, no privilege decision has been made, every duplicate, missing attachment and unclear item is flagged, no metadata is invented, and the count matches.
10. **Add the review step.** End with a sign-off box for the supervising lawyer to review the index and decide on privilege and disclosure. Nothing is finalised or disclosed before that.

## Output format

```markdown
**Document index:** [MATTER] | **Purpose:** [bundle index, exhibit list, discovery list] | **Scope:** [N documents] | **Compiled:** [DATE]

**How to read:** numbers are [provisional or final]; dates are as written on the document; descriptions are neutral and not a view on relevance or privilege.

**Index**
| No. | Date | Type | Author | Recipient | Description | Pages | Notes |
|-----|------|------|--------|-----------|-------------|-------|-------|

**Possible duplicates and versions**
| No. | Document | Possible match or version | Why flagged | For the lawyer or user to confirm |
|-----|----------|----------------------------|--------------|-----------------------------------|

**Missing attachments and referred documents**
| Referred to in | What is missing | Reference in the document | For whom |
|----------------|-----------------|---------------------------|----------|

**Possible privilege or confidentiality (for the lawyer to decide)**
| No. | Document | Indicator shown on the document | For the lawyer to decide |
|-----|----------|---------------------------------|---------------------------|

**Items to check**
| No. | Issue (illegible date, unknown author, missing page) | For whom |
|-----|------------------------------------------------------|----------|

**Supervising lawyer review:** [ ] accepted [ ] amendments needed
```

## Example

**Input:** A set of 12 documents in `[MATTER]`, including an email chain, a letter, an invoice, a handwritten note, a draft agreement, a duplicate scan of the letter, an email referring to an attached schedule not supplied, a note appearing to record legal advice, and a scan showing page 2 of 4 with the other pages absent.

**Output (abridged):**

- **Index rows:** 1, letter dated `[DATE 1]` from `[AUTHOR]` to `[RECIPIENT]`, "Letter confirming delivery date", 2 pages; 2, email chain dated `[DATE 2]`, "Email exchange about the delivery schedule", 3 pages; 3, invoice dated `[DATE 3]`, "Invoice for [DESCRIPTION]", 1 page; 4, undated handwritten note, "Note of a phone call", 1 page; 5, draft agreement dated `[DATE 4]`, "Draft agreement", 4 pages; and the remaining entries in the same format.
- **Possible duplicates:** 6 appears to be an exact copy of 1, same date, author and text, flagged for confirmation; none removed.
- **Missing attachments:** 2 refers to an attached schedule that is not in the supplied set.
- **Possible privilege:** 9 appears to record legal advice, marked for the lawyer to decide; it remains in the index.
- **Items to check:** 4 is undated and the author is illegible; 7 shows page 2 of 4 and the other pages are not in the set; 8 shows no date.
- **Supervising lawyer review:** left blank for the lawyer.

## Limits and safety

- Not legal advice. The supervising lawyer reviews the index and decides all questions of privilege, confidentiality, relevance and disclosure.
- Never decide privilege or confidentiality. Flag possible privilege only, never remove, redact or exclude a document on the assistant's own judgement, and never label a document as not privileged. If unsure, flag it.
- Never invent facts, dates, authors, recipients, page counts, descriptions or citations. Record undated, illegible or not shown where the document does not give the information.
- Keep descriptions short and neutral. Do not characterise a document, assess its strength, comment on credibility, or argue anything.
- Never delete, merge or alter originals. Possible duplicates, versions and gaps are reported for the user or lawyer to resolve.
- Keep personal and confidential information to the minimum and only in approved tools. Use placeholders and labels, and do not paste full privileged or sensitive documents where a short extract suffices.
- Privilege and disclosure rules differ between jurisdictions and matters. Follow the supervising lawyer and the organisation's procedure.
