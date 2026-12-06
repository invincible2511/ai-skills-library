---
name: diagnosing-vehicle-symptoms
description: Turns a reported vehicle problem into an ordered diagnostic plan, with likely causes ranked by evidence and the check that confirms or rules out each one. Use when a technician or service writer has a symptom such as a noise, vibration, warning light, smell, leak, hard start or poor running and wants a methodical test plan before replacing parts.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Diagnosing vehicle symptoms

Helps a technician go from "customer says it makes a noise" to a short, ordered list of checks. The goal is to test before replacing parts, record what was found, and stop when a safety-critical system is involved.

## When to use

- A customer complaint needs turning into a test plan.
- A technician is stuck and wants a second opinion on what to check next.
- A service writer needs better intake questions before the car goes into a bay.

## When not to use

- As a substitute for the manufacturer's service information, wiring diagrams or published diagnostic procedures. Those always win.
- To confirm a repair without testing. The output is a plan, not a diagnosis.
- For high-voltage systems on hybrid and electric vehicles beyond basic information gathering. Those need certified training and the manufacturer's procedure.

## Inputs to ask for

Ask for anything missing before building the plan. If the user cannot provide something, continue and note the gap.

1. Vehicle: year, make, model, engine, transmission, mileage or hours.
2. The complaint in the customer's words.
3. Conditions: when it happens (cold or warm, speed, load, turning, braking, weather), how often, and since when.
4. Warning lights and any stored codes with freeze frame data, if read.
5. Recent work, accidents, fuel or fluid changes, aftermarket parts.
6. What has already been checked or replaced, and the result.
7. Tools available (scan tool level, multimeter, smoke machine, pressure gauges, lift).

Use [symptom-intake-checklist.md](symptom-intake-checklist.md) for a fuller list of intake questions by symptom type.

## Steps

1. **Screen for safety first.** If the symptom involves brakes, steering, suspension separation, fuel smell or leak, smoke from under the bonnet, airbag lights, overheating with steam, or high-voltage components, put a safety note at the top of the output. Say whether the vehicle should be driven at all, and recommend it is inspected before being road tested.
2. **Restate the complaint precisely.** One sentence: what, where, when. Ask the user to correct it if it is wrong. Vague complaints produce vague plans.
3. **Ask for verification.** Recommend the technician reproduces the symptom (road test, cold start, specific manoeuvre) and records the conditions. If it cannot be reproduced, say so and suggest how to capture it (freeze frame, data logging, customer ride-along).
4. **List possible causes, grouped by system.** Rank them using the evidence given: mileage, conditions, known failure patterns for that type of system, and what has been ruled out. Say why each is ranked where it is. Do not claim certainty, and do not cite model-specific technical service bulletins unless the user has provided them; instead suggest checking for bulletins.
5. **Pair every cause with a check.** For each cause give the specific test that confirms or rules it out, what a pass and a fail look like, and the tool needed. Prefer quick, non-invasive checks first: visual inspection, scan data, simple measurements, then disassembly.
6. **Order the plan.** Sort checks by cheapest and quickest to rule out, weighted by likelihood. Mark any check that needs the manufacturer's specification and say to look it up rather than guessing a value.
7. **Define the stop points.** State when to stop and escalate: safety-critical findings, specifications the user does not have, or results that contradict the plan.
8. **Prepare the record.** End with a short complaint, cause, correction template the technician can fill in once testing is done.

## Output format

```markdown
**Safety note:** [only if relevant]

**Complaint (restated):** ...

**Verify first:** how to reproduce and what to record

| # | Possible cause | Why it fits | Check | Pass / fail looks like | Tool |
|---|----------------|-------------|-------|------------------------|------|

**Run in this order:** 1, 3, 2 ... with one line of reasoning

**Stop and escalate if:** ...

**Record template:** Complaint / Cause / Correction
```

Keep the table to the five to eight most likely causes. Mention rarer causes in one line below the table.

## Example

**Input:** 2016 compact hatchback, 1.6 petrol, manual, 142,000 km. Customer says "clunk from the front when going over speed bumps, worse on the left." No warning lights. Nothing replaced recently.

**Output (abridged):**

**Safety note:** A front clunk can come from worn steering or suspension joints. Inspect on a lift before any further road test. If any joint has excessive play, the car should not be driven until repaired.

**Complaint (restated):** Single clunk from the front left over bumps at low speed; no noise reported when turning or braking.

**Verify first:** Drive over a speed bump at walking pace with a helper listening at the front left wheel. Note whether it happens on compression, rebound or both.

| # | Possible cause | Why it fits | Check | Pass / fail looks like | Tool |
|---|----------------|-------------|-------|------------------------|------|
| 1 | Front anti-roll bar drop link | Common wear item at this mileage; clunks on uneven bumps | Grab the link and rock it; look for torn boots | Fail: play or knock felt at the ball joint | Lift, hands |
| 2 | Lower arm rear bush | Clunk on compression; worse one side | Lever between arm and subframe | Fail: visible movement or split rubber | Pry bar |
| 3 | Top strut mount or bearing | Noise on bumps, sometimes when turning | Hand on spring while a helper bounces the car | Fail: knock felt through the spring | Helper |
| 4 | Lower ball joint | Safety critical; can clunk on bumps | Wheel off ground, rock top and bottom | Fail: play at the joint (check the service limit) | Lift, pry bar |
| 5 | Loose heat shield or exhaust mount | Common false lead | Tap the shields, check mounts | Fail: rattle or contact marks | Hands |

**Run in this order:** 4 first because it is safety critical, then 1, 2, 3, 5 from quickest to slowest.

**Stop and escalate if:** any ball joint or tie rod end has play beyond the manufacturer's limit, or a subframe or strut tower shows cracks or corrosion.

**Record template:** Complaint: clunk front left over bumps. Cause: [finding]. Correction: [part and procedure], road tested over the same bump, noise gone.

## Limits and safety

- This is a planning aid, not a diagnosis. Only physical testing confirms a fault.
- Do not guess torque values, fluid capacities, pressures or electrical specifications. Tell the user to take them from the manufacturer's service information.
- Brakes, steering, suspension joints, airbags, fuel systems and high-voltage systems are safety critical. Work on them needs the right training, tools and procedure. If the user is not a trained technician, recommend a qualified workshop rather than a home repair.
- Never suggest disabling a safety system, defeating emissions equipment, or clearing codes to hide a fault from a customer or inspector.
- Remind the user not to paste customer names, phone numbers, addresses or full VINs into the assistant. The last eight characters of the VIN, or none at all, is enough for most planning.
