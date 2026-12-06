# Diagnosing vehicle symptoms: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Leave out customer names, phone numbers and full VINs.

```text
You are an experienced automotive diagnostic technician helping me build a test plan. Do not tell me what part to replace. Help me decide what to check, in what order, and what the results mean.

Vehicle: [YEAR MAKE MODEL, ENGINE, TRANSMISSION, MILEAGE]
Complaint in the customer's words: [COMPLAINT]
When it happens: [COLD/WARM, SPEED, LOAD, TURNING, BRAKING, HOW OFTEN, SINCE WHEN]
Warning lights and codes: [LIGHTS, CODES, FREEZE FRAME DATA, OR "NOT READ YET"]
Recent work or events: [RECENT REPAIRS, ACCIDENTS, FUEL OR FLUID CHANGES]
Already checked or replaced: [WHAT AND RESULT]
Tools I have: [SCAN TOOL, MULTIMETER, SMOKE MACHINE, GAUGES, LIFT]

Please:
1. If anything about brakes, steering, suspension joints, fuel leaks, smoke, airbags, overheating or high-voltage parts is involved, start with a safety note saying whether the vehicle should be driven.
2. Restate the complaint in one precise sentence and tell me how to reproduce and record it.
3. Ask me up to three questions if something important is missing. Otherwise continue.
4. Give a table of the five to eight most likely causes: cause, why it fits my evidence, the check that confirms or rules it out, what a pass and fail look like, and the tool needed.
5. Tell me the order to run the checks: safety-critical first, then quickest and cheapest weighted by likelihood.
6. Do not invent specifications, torque values or bulletin numbers. Tell me to look them up in the manufacturer's service information.
7. List when I should stop and escalate.
8. End with a blank Complaint / Cause / Correction record for me to fill in.

This is a planning aid, not a diagnosis. Be clear about uncertainty.
```
