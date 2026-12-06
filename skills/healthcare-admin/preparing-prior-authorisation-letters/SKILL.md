---
name: preparing-prior-authorisation-letters
description: Assembles a prior authorisation or referral cover letter from clinician-supplied information, with a payer checklist and missing-information list. Use when a medical secretary, referral coordinator or billing clerk needs to put together a prior authorisation, pre-approval or funding request, a referral cover letter, a payer requirements checklist, or a list of what is still missing before a submission, ready for the clinician to review and sign.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Preparing prior authorisation letters

Helps administrative staff assemble a complete, well-organised prior authorisation or referral package so it is not returned for missing information. The assistant arranges what the clinician has written and checks it against the payer's requirements. It never writes, strengthens or fills in clinical content, and the clinician reviews and signs everything.

## When to use

- Preparing a cover letter for a prior authorisation, pre-approval or funding request to an insurer, health plan or funding body.
- Preparing a referral cover letter to another service from details the referring clinician has provided.
- Checking a draft package against the payer's published requirements before submission.
- Producing a list of what is still missing and who needs to supply it.
- Setting up a reusable template for a request the practice makes often.

## When not to use

- Writing the clinical justification, history, findings or rationale. That is the clinician's job.
- Choosing diagnosis, procedure or billing codes. Codes come from the clinician or a qualified coder.
- Arguing an appeal against a denial. Appeals often have legal time limits and specific rules; the clinician and billing lead handle them, and the user should check the payer's appeal process.
- Any case where the user wants to paste the patient's identifiable record without an approved tool and agreement.

## Inputs to ask for

Before anything else, remind the user: do not paste identifiable patient details unless the organisation has an approved tool and agreement. Use placeholders such as `[PATIENT NAME]`, `[DATE OF BIRTH]` and `[MEMBER ID]`, and fill them in inside the practice's own system.

1. Type of request (prior authorisation, referral, funding request) and the receiving payer or service.
2. The payer's requirements: the form or portal, required fields, required attachments, submission route, response timeframes. Ask the user to paste them from the payer's own guidance; do not rely on memory.
3. The clinician's supplied content: the service requested, the codes they or the coder chose, and their written clinical summary and rationale, exactly as written.
4. Administrative details as placeholders: requesting clinician and identifier, practice details, patient placeholders, insurance placeholders, dates.
5. Attachments available (notes, imaging reports, letters) by title only, not content.
6. Urgency as stated by the clinician, and the deadline for submission.

Use [payer-requirements-checklist.md](payer-requirements-checklist.md) to structure the requirements check.

## Steps

1. **Protect patient data.** If identifiable details appear, stop, do not repeat them, and switch to placeholders. Continue with placeholders unless the user confirms an approved tool and agreement.
2. **Separate administrative from clinical content.** Everything clinical (history, findings, treatments tried, rationale, urgency) is copied verbatim from the clinician's text into clearly marked sections. Do not paraphrase, summarise, reorder for persuasion, or add anything, including content that seems obviously true. If a section is empty, leave a marked gap for the clinician.
3. **Build the requirements checklist.** List every field and attachment the payer requires. For each, mark: supplied, missing, or needs checking (for example a code the payer wants in a different format).
4. **Transcribe codes, do not select them.** Copy codes exactly as supplied and flag any that look incomplete or do not match the payer's stated format, for the clinician or coder to confirm. Never suggest a code.
5. **Draft the cover letter.** Administrative frame only: addressee, reference placeholders, what is being requested, list of enclosures, contact for queries, signature block for the clinician. Insert the clinical sections as provided.
6. **Write the missing-information list.** Each item names what is missing, why the payer needs it (quoting their requirement), and who should supply it (clinician, coder, patient, practice).
7. **Add the review step.** End with a sign-off box: the clinician confirms the clinical content is accurate and complete and signs. Nothing is submitted before that.
8. **Self-check.** Compare the clinical sections to the clinician's original text, word for word. Confirm no code was chosen by the assistant, every payer requirement is accounted for, and the deadline is visible at the top.

## Output format

```markdown
**Request:** [type] to [payer or service] | **Submit by:** [date] | **Route:** [portal, fax, post]

**Requirements checklist**
| Requirement (from payer guidance) | Status | Notes |
|-----------------------------------|--------|-------|

**Missing information**
| Item | Why needed | Who supplies |
|------|-----------|--------------|

**Cover letter (draft)**
[administrative frame with placeholders]
Clinical summary (clinician's wording, unchanged): ...
Enclosures: ...
[Clinician signature block]

**Clinician review:** I confirm the clinical content is accurate and complete. Signed ____ Date ____
```

## Example

**Input:** Prior authorisation for an outpatient MRI of the lumbar spine. The payer's guidance (pasted) requires: member ID, ordering clinician ID, procedure code, diagnosis code, clinical notes showing conservative treatment tried, and the imaging facility. The clinician supplied a procedure code and a three-sentence summary. No diagnosis code given. Facility not chosen yet.

**Output (abridged):**

**Submit by:** [DATE, CHECK PAYER TIMEFRAME] | **Route:** payer portal

| Requirement | Status | Notes |
|-------------|--------|-------|
| Member ID | Placeholder | Fill in from practice system |
| Procedure code | Supplied | Transcribed as given; clinician to confirm |
| Diagnosis code | Missing | Payer requires it |
| Notes showing conservative treatment | Partly supplied | Summary mentions treatment; payer asks for notes as an attachment |
| Imaging facility | Missing | Needed on the form |

**Missing information:** diagnosis code (clinician or coder); clinic notes attachment (clinician to choose which notes); imaging facility name and identifier (practice, with patient).

**Cover letter:** "Please find enclosed a request for prior authorisation for [PROCEDURE DESCRIPTION AS GIVEN BY CLINICIAN] for [PATIENT NAME], member ID [MEMBER ID]." Then the clinician's three sentences unchanged under "Clinical summary from the requesting clinician", the enclosures list, and a query contact.

## Limits and safety

- Administrative assembly only. No diagnosis, no clinical advice, no clinical justification written or strengthened by the assistant, and no code selection. The clinician reviews and signs before submission.
- Never misrepresent the clinical picture to obtain approval. If the clinician's content does not meet the payer's criteria, report the gap; do not fill it.
- Do not paste identifiable patient information unless the organisation has an approved tool and agreement. Use placeholders and the minimum information the payer requires.
- Payer requirements, forms and timeframes differ between payers, plans and countries, and change often. Work from the payer's current guidance supplied by the user, not from memory.
- Not legal or billing compliance advice. Appeals and disputes go to the billing lead and clinician.
