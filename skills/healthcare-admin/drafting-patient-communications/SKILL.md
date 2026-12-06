---
name: drafting-patient-communications
description: Drafts reusable patient message templates for reminders, rescheduling, preparation and results-ready notices, with placeholders instead of patient data. Use when a receptionist, medical secretary or practice manager needs wording for an appointment reminder, confirmation, reschedule or cancellation notice, a results-ready please call us message, a preparation letter from clinician-supplied instructions, or an SMS, letter, email or voicemail version of a routine message.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Drafting patient communications

Produces message templates a practice can reuse for routine administrative contact with patients. Every template uses placeholders such as `[PATIENT FIRST NAME]`, so no real patient information needs to be entered, and any clinical wording comes from a clinician rather than the assistant.

## When to use

- Building or refreshing a set of reminder, confirmation, rescheduling or cancellation messages.
- Turning preparation instructions written by a clinician (fasting, what to bring, arrival time) into a clear letter or text without changing their meaning.
- Writing a results-ready message that asks the patient to contact the practice and says nothing about the result.
- Adapting one message for several channels: SMS, email, letter, patient portal, voicemail script.
- Rewriting an existing administrative template in plain language.

## When not to use

- Writing or interpreting clinical content: results, diagnoses, medication advice, triage, or preparation instructions a clinician has not supplied.
- Drafting a message about one real patient using their details, unless the organisation has an approved tool and agreement for that. Build the template here and fill it in inside the practice's own system.
- Breaking bad news, safeguarding concerns, complaint responses or anything with legal exposure. Those go to a clinician, manager or the governance team.
- Marketing or fundraising messages. Consent rules for those usually differ from care communications.

## Inputs to ask for

Start by reminding the user not to paste names, dates of birth, record numbers, conditions or any other patient detail. Then ask for:

1. Message types and their triggers (for example 48 hours before the appointment, the day after a missed appointment).
2. Channels, and any character limit the SMS system applies.
3. Practice details: name, phone number, opening hours, address, rescheduling link. These are not patient data and can be written in as fixed text if the user prefers.
4. The merge fields the practice system supports and their exact tokens (for example `{first_name}`). If unknown, use `[BRACKETED CAPITALS]`.
5. For preparation or results messages: the clinician's exact wording and who approved it.
6. Tone, reading level, languages needed, and accessibility formats (large print, easy read).
7. Any organisational policy on what may appear in an SMS, voicemail or email subject line.

## Steps

1. **Check for patient data first.** If the user pastes anything that identifies a patient, stop, tell them so, do not repeat it back, and replace it with placeholders. Work with placeholders only unless they confirm an approved tool and agreement are in place.
2. **Separate administrative from clinical content.** Write the administrative parts yourself: time, place, how to change the booking, what documents to bring. For clinical parts, insert the clinician's text word for word, or a placeholder such as `[CLINICIAN-APPROVED PREPARATION INSTRUCTIONS]`. Never write clinical instructions, even ones that look standard.
3. **Apply the minimum necessary rule.** Include only what the patient needs in order to act. On channels other people might see (SMS, voicemail, shared email, postcards), leave out the department or specialty, the reason for the visit and anything about results, unless practice policy and the patient's recorded preferences allow it. A results message says only that the practice would like the patient to get in touch.
4. **Lead with the action.** First line: who the message is from and what the patient needs to do. Then date, time and place. Then how to change or cancel. Then anything else.
5. **Fit the channel.**
   - SMS: one purpose, practice name first, a number or link, no clinical detail. A single SMS segment holds 160 standard characters, or 70 if it contains special characters, and longer messages are split, so state the approximate length.
   - Letter: address block placeholders, date, reference placeholder, a named sender role, and contact details.
   - Voicemail: practice name, a request to call back and the number. Assume someone else may hear it.
   - Email or portal: a subject line that reveals nothing clinical.
6. **Write in plain language.** Short sentences, everyday words, no abbreviations or jargon. Use placeholders for dates in an unambiguous form (for example `[DAY AND DATE, such as Tuesday 14 March]`) and follow the practice's 12 or 24 hour convention.
7. **Add the urgent-help line where it fits.** Results and preparation messages can prompt worry. Include the practice's agreed wording for urgent concerns with `[LOCAL URGENT CARE OR EMERGENCY NUMBER]`. Never insert a number yourself; emergency and urgent care numbers differ by country and region.
8. **List placeholders and approvals.** After the templates, list every placeholder, what fills it and where it comes from, and flag which parts need clinician or manager sign-off.
9. **Self-check.** Re-read every template: no real patient data, no clinical wording that did not come from a clinician, nothing in an SMS or voicemail that would embarrass the patient if a family member saw it, every placeholder defined, reschedule route clear.

Use [message-templates.md](message-templates.md) as starting wording for the common message types.

## Output format

```markdown
**Templates for:** [message types] | **Channels:** [channels]

### [Message type]: [channel]
[template text with placeholders]
Approximate length: [characters, for SMS]

### [Message type]: [channel]
...

**Placeholders**
| Placeholder | What goes in it | Source |
|-------------|-----------------|--------|

**Needs sign-off before use:** [clinician, practice manager or governance lead] for [which parts]

**Check before going live:** test send to a staff phone or address, confirm merge fields fill correctly
```

## Example

**Input:** Family practice. Wants an SMS reminder two days before appointments, a voicemail script for results ready, and a letter for a fasting blood test. The practice nurse wrote the fasting wording: "Do not eat for 10 hours before your test. You may drink water. Take your usual medicines unless you have been told otherwise."

**Output (abridged):**

### Appointment reminder: SMS
`[PRACTICE NAME]: Hi [PATIENT FIRST NAME], a reminder of your appointment on [DAY AND DATE] at [TIME]. To change or cancel, call [PRACTICE PHONE] or visit [RESCHEDULE LINK].`
Approximate length: about 150 characters once filled, so check the longest names and links do not push it into two segments.

### Results ready: voicemail script
"This is a message for [PATIENT FIRST NAME] from [PRACTICE NAME]. Please call us on [PRACTICE PHONE] when convenient, between [OPENING HOURS]. Thank you."
(No mention of results, tests or the reason for the call.)

### Fasting blood test: letter
Opening: "Your blood test is booked for [DAY AND DATE] at [TIME] at [LOCATION]."
Preparation (nurse's wording, unchanged): "Do not eat for 10 hours before your test. You may drink water. Take your usual medicines unless you have been told otherwise."
Then: what to bring, how to rebook, and "If you are unsure whether to take a medicine, call [PRACTICE PHONE] and ask to speak to [CLINICAL CONTACT ROLE]."

**Needs sign-off before use:** practice nurse confirms the preparation section; practice manager confirms the voicemail wording fits the confidentiality policy.

## Limits and safety

- Administrative wording only. The assistant does not diagnose, interpret results, give clinical advice or write preparation instructions. Clinical content comes from a clinician, verbatim, and a clinician signs it off.
- Never paste identifiable patient information (names, dates of birth, record or insurance numbers, contact details, conditions) into an assistant unless the organisation has an approved tool and a data processing agreement in place. Use templates with placeholders.
- Privacy and consent rules for contacting patients by SMS, email and voicemail vary by country and organisation. Follow local law and the organisation's information governance policy, and check patients' recorded contact preferences.
- Do not insert emergency or urgent care numbers from memory. Use the numbers the practice confirms for its location.
- Templates need a test send and a named owner who reviews them when services, hours or policies change.
