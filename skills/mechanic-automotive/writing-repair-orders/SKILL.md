---
name: writing-repair-orders
description: Turns technician notes into a clear repair order in complaint, cause, correction format, recording tests, results, parts and recommendations accurately. Use when a technician or service advisor needs to write up a job card, repair order story, work order notes, warranty claim narrative, goodwill request or declined-work record from shorthand notes, scan results and parts used, for the customer, the warranty provider or the shop's records.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing repair orders

Helps a technician turn bay notes into a repair order that a customer, a warranty reviewer or another technician can follow a year later. Every line must describe something that was actually done or observed, in the order it happened.

## When to use

- A job is finished and the notes are shorthand, out of order or missing results.
- A warranty or extended-cover claim needs a narrative that shows the diagnosis supports the repair.
- A job was diagnosed but not repaired, and the findings and recommendations need recording.
- A comeback or repeat repair needs a clear record of what was done the first time.

## When not to use

- To write up work that was not performed, or tests that were not run.
- To change mileage, dates, times or labour figures from what was recorded.
- To decide the cause of a fault. Diagnosis comes first; see the shop's diagnostic process.
- As a substitute for a warranty provider's own claim rules. Their policy manual wins on format, labour codes and required evidence.

## Inputs to ask for

Ask for anything missing. Where a fact is unclear, mark it `[CONFIRM]` instead of filling it in.

1. Vehicle: year, make, model, engine, mileage in and out. A partial VIN only if the shop's system needs it.
2. The customer's complaint in their words, and any extra concerns added later.
3. The technician's notes: how the complaint was verified, every test performed, and each result with the value measured.
4. Codes read (with status) and any service information, bulletins or campaigns used.
5. The cause as the technician concluded it, and the failed part and how it failed, if known.
6. The correction: parts with part numbers and quantities exactly as recorded, fluids, procedures, programming or relearns, and labour time if the shop records it.
7. Post-repair checks: road test, re-scan, measurements after repair.
8. Recommendations and declined work, with the technician's urgency for each.
9. Who the record is for: customer copy, internal, warranty or extended-cover provider.

Use [repair-order-checklist.md](repair-order-checklist.md) before finalising, especially for warranty.

## Steps

1. **Separate the lines.** One complaint, cause, correction block per customer concern. Do not merge unrelated jobs into one story.
2. **Write the complaint.** Start with the customer's words in quotation marks. Add a "Verified" line stating how the technician reproduced it and under what conditions. If it could not be reproduced, write "Could not duplicate" and what was tried.
3. **Write the cause as a chain of evidence.** List the tests in the order performed, each with its result and the measured value. Where the technician compared against a specification, say the value was within or outside the manufacturer's specification; include the figure only if the notes include it. End with the conclusion: the failed part or condition and how it failed. The tests must support the conclusion; if they do not, flag the gap.
4. **Write the correction.** State what was replaced, repaired, adjusted or cleaned, with part numbers and quantities exactly as given. Note procedures followed (for example "per manufacturer procedure"), programming, relearns or calibrations, and codes cleared. Never write "replaced" for something that was only inspected.
5. **Record the verification.** State the post-repair checks and results: road test under the original conditions, re-scan with no codes returned, measurements after repair.
6. **Record recommendations separately.** List anything found but not done, with the evidence and the technician's urgency. If the customer declined, record that it was advised and declined, and the date, in neutral words.
7. **Note pre-existing conditions.** Record damage or issues observed on arrival (for example a cracked bumper, a warning light already on, aftermarket wiring) factually, without blame.
8. **Adjust for the audience.** Customer copy: plain wording, explain abbreviations. Warranty: precise, failure mode stated, causal part identified, all required references included. Internal: can keep shop-standard abbreviations.
9. **Self-check for accuracy.** Every test has a result. Every part has a number and quantity, or is marked `[CONFIRM]`. Nothing appears that is not in the notes. Mileage, dates and labour figures are unchanged.

## Output format

```markdown
**Line [A]: [short title]**

**Complaint:** Customer states "[words]".
Verified: [how reproduced, conditions]. / Could not duplicate: [what was tried].

**Cause:**
1. [Test performed]: [result, value, within/outside manufacturer specification]
2. ...
Conclusion: [failed part or condition] [failure mode].

**Correction:** [Action] [part description], part number [as recorded], qty [n]. [Procedure, programming, relearn.] [Codes cleared.]
Verified repair: [road test / re-scan / measurement results].

**Recommendations:** [item], [evidence], [urgency]. Customer [approved / declined on date / to decide].

**Notes:** [pre-existing conditions, items marked CONFIRM]
```

## Example

**Input (technician notes):** "cust says ac blowing warm since last wk. verified, centre vent 24C at idle ambient 30C. no codes. gauges: low side low, high side low. dye + uv found oil and dye on condenser face, lower RH, looks like stone hit. replaced condenser pn [from parts invoice] qty 1, new o rings x2. evac, vac hold ok, charged to spec weight per underbonnet label. vent 7C after. cabin filter dirty, cust declined. front bumper scuff on arrival."

**Output (abridged):**

**Line A: Air conditioning blowing warm**

**Complaint:** Customer states "AC blowing warm since last week".
Verified: centre vent temperature 24 C at idle, ambient 30 C.

**Cause:**

1. Scanned for codes: none stored.
2. Connected service gauges: low side and high side pressures both low, consistent with low refrigerant charge.
3. UV dye inspection: oil and dye residue on the condenser face, lower right, with impact damage consistent with a stone strike.
Conclusion: condenser leaking from impact damage.

**Correction:** Replaced condenser, part number [CONFIRM from parts invoice], qty 1. Replaced O-rings, qty 2. Evacuated system, vacuum held. Recharged to the specified weight from the under-bonnet label.
Verified repair: centre vent 7 C at idle, same conditions.

**Recommendations:** Cabin air filter visibly dirty, can affect airflow. Customer declined.

**Notes:** Scuff on front bumper noted on arrival.

## Limits and safety

- Never add, alter or backdate entries. A repair order is a legal and commercial record in many places, and false entries on warranty claims can amount to fraud.
- Do not invent part numbers, specifications, labour operation codes or bulletin references. Mark unknowns `[CONFIRM]`.
- Warranty and extended-cover providers set their own documentation rules. Follow their policy manual and the shop's procedure.
- Record retention periods, refrigerant handling records and declined-work requirements vary by country and region. Check local rules.
- Do not paste customer names, phone numbers, addresses, registration plates or full VINs into the assistant. Add them in the shop's system afterwards.
