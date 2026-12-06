---
name: explaining-billing-statements
description: Explains an itemised patient bill or statement in plain language, covering charges, adjustments, payments, balance and what to ask the insurer. Use when billing or front-desk staff need to answer a patient asking why they owe this amount, what an adjustment or write-off line means, why the insurer paid less, how the balance was worked out, or need a plain-language statement explanation letter or phone script based on the practice's own billing information.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Explaining billing statements

Helps billing and front-desk staff explain a patient's statement clearly: what each line is, how the numbers add up to the balance, and what the patient can ask their insurer or the practice. The explanation uses only the practice's own information and the documents in front of the user. It does not decide what insurance should cover or give legal advice.

## When to use

- A patient has called or written asking what their statement means or why they owe the balance.
- Staff want a plain-language explanation to send with a statement, or a phone script for common questions.
- Checking that a statement's arithmetic is consistent before explaining it.
- Writing a reusable glossary of the terms on the practice's statements.

## When not to use

- Deciding whether a service should have been covered, or telling the patient their insurer is wrong. Only the insurer can determine coverage under the patient's plan.
- Advising on disputes, debt collection, consumer rights or legal remedies. Refer to the billing lead, the insurer's process or an appropriate adviser.
- Explaining what the treatment was or why it was needed. Clinical questions go to the clinician.
- Changing a bill, agreeing discounts or payment plans, unless the practice's written policy allows staff to.

## Inputs to ask for

Remind the user first: remove the patient's name, address, date of birth, account and policy numbers before pasting. Keep only the line items, dates of service, amounts and the codes or descriptions printed on the statement.

1. The statement lines: date of service, description, charge, adjustments, insurer payments, patient payments, balance.
2. Any insurer remittance or explanation of benefits the practice holds for those lines, de-identified, with the reason codes and their descriptions as printed.
3. The practice's own information: what its adjustment types mean, payment options, payment plan policy, financial assistance policy, contacts for billing questions.
4. The patient's question, in their words.
5. The format needed: letter, email, phone script or notes for the staff member.

## Steps

1. **Strip identifiers.** If anything identifying the patient is pasted, tell the user, do not repeat it, and work only with amounts, dates and descriptions.
2. **Check the arithmetic.** Total charges minus adjustments, minus insurer payments, minus patient payments, should equal the balance. If it does not, stop and tell the staff member which figure is out and by how much. Do not explain a statement that does not add up; it needs correcting first.
3. **Group the lines.** For each date of service: what was charged, what was reduced and why (as the practice or insurer describes it), what the insurer paid, what the patient has paid, and what is left.
4. **Translate each term.** Use the practice's own definitions. Common examples, worded generally because terms differ between countries and insurers: a charge is the practice's listed price; an adjustment is a reduction the practice applied, often because of an agreement with the insurer; the insurer payment is what the insurer has paid so far; the patient responsibility is what the insurer's statement says the patient owes. If a reason code's meaning is not in the documents, say it needs to be checked with the insurer rather than guessing.
5. **Answer the patient's actual question first.** Lead with the direct answer in one or two sentences, then the breakdown.
6. **Give questions for the insurer.** Where the balance depends on the insurer's decision, list specific questions the patient can ask, such as how the payment was calculated, whether the amount was applied to a deductible or similar cost share, and how to request a review. Do not predict the answer.
7. **State the practice's options.** Payment methods, plans or assistance only as set out in the practice's policy, with the contact for billing questions.
8. **Self-check.** Numbers in the explanation match the statement exactly, no coverage or legal opinion has crept in, no clinical explanation, reading level suitable for the public, and no identifiers.

## Output format

```markdown
**Short answer:** [one or two sentences answering the patient's question]

**How your balance is worked out**
| Date of service | Service | Charge | Adjustment | Insurer paid | You paid | Balance |
|-----------------|---------|--------|------------|--------------|----------|---------|
| Total | | | | | | [balance] |

**What the lines mean:** [plain-language notes, practice definitions only]

**Questions you may want to ask your insurer:** ...

**Your options with us:** [from practice policy]
**Questions about this bill:** [PRACTICE BILLING CONTACT]
```

## Example

**Input:** Patient asks: "My insurance paid, so why do I still owe 85.00?" Statement lines (de-identified): one visit, charge 240.00, contractual adjustment 95.00, insurer paid 60.00, patient paid 0.00, balance 85.00. The insurer remittance lists 85.00 as patient responsibility with the reason "applied to deductible". Practice offers payment by card or a three-month plan for balances over a set amount.

**Output (abridged):**

Arithmetic check: 240.00 minus 95.00 minus 60.00 minus 0.00 equals 85.00. Consistent.

**Short answer:** Your insurer paid part of this visit and, according to their statement, counted 85.00 towards your deductible, which is the amount you pay yourself before your plan pays more. That 85.00 is the balance.

| Date | Service | Charge | Adjustment | Insurer paid | You paid | Balance |
|------|---------|--------|------------|--------------|----------|---------|
| [DATE] | Office visit | 240.00 | 95.00 | 60.00 | 0.00 | 85.00 |

**What the lines mean:** The adjustment of 95.00 is a reduction we apply under our agreement with your insurer; you do not owe it.

**Questions for your insurer:** How much of my deductible is left this year? Can you confirm the 85.00 was applied correctly? How do I ask for a review if I disagree?

**Your options with us:** card payment, or a payment plan if the balance qualifies under our policy. Call [BILLING CONTACT].

## Limits and safety

- Explains the practice's statement using the practice's own information. It does not determine coverage, interpret the patient's insurance contract, or give legal, debt or financial advice.
- Do not paste identifiable patient information or account and policy numbers into an assistant unless the organisation has an approved tool and agreement. Amounts, dates and service descriptions are enough.
- Insurance terms, patient rights and billing rules differ by country, insurer and plan. Do not state any rule as universal; refer the patient to their insurer or the practice's billing lead.
- If the statement does not add up, it is corrected before anyone explains it to the patient.
- No clinical explanations. Questions about why a service was provided go to the clinician.
