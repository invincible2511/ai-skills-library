---
name: interpreting-diagnostic-trouble-codes
description: Turns OBD-II trouble codes, freeze frame data and symptoms into an ordered test plan that treats each code as a condition to verify, not a part to replace. Use when a technician has a scan tool readout with codes such as P0171, P0300 or U0100, pending, stored or permanent codes, freeze frame or fuel trim data, and wants to know what the code means, what could set it and which tests to run first.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Interpreting diagnostic trouble codes

Helps a technician read a set of fault codes the way the control module meant them: as a report that a monitored circuit or condition was out of range. The output is an ordered test plan that leads to a confirmed cause, never a parts list driven by the code alone.

## When to use

- A scan shows one or more codes and the technician wants a plan before touching anything.
- Several codes are stored across modules and it is unclear which is the cause and which are knock-on effects.
- A code keeps coming back after a part was replaced.
- A service writer needs to explain why diagnosis time is needed before a repair can be quoted.

## When not to use

- To give the definition of a manufacturer-specific code from memory. Those must come from the manufacturer's service information or a scan tool that reads that make properly.
- As a replacement for the manufacturer's diagnostic flowchart for that code. Where one exists, it wins.
- To clear codes for an inspection or sale without fixing the fault.
- For high-voltage hybrid and electric vehicle faults beyond reading and recording codes. Those need certified training and the manufacturer's procedure.

## Inputs to ask for

Ask for anything missing. If the user cannot provide it, continue and note the gap.

1. Vehicle: year, make, model, engine, transmission, mileage, and market if known (code definitions can differ by region).
2. Every code from every module, exactly as read, with its status (pending, confirmed or stored, permanent, history) and the module it came from.
3. Freeze frame data for each code: engine speed, load, coolant temperature, vehicle speed, short and long term fuel trims, and anything else captured.
4. The symptom, if any, and whether the customer noticed it when the light came on.
5. Readiness monitor status and any live data already looked at.
6. Recent work, parts already replaced, and whether codes have been cleared since.
7. Tools available: scan tool level (generic or manufacturer level), multimeter, oscilloscope, smoke machine, fuel pressure gauge.

Use [code-structure-reference.md](code-structure-reference.md) to decode the code format and status types.

## Steps

1. **Record before anything is cleared.** Tell the user to save all codes, statuses and freeze frame data from every module first. Clearing erases freeze frame and resets readiness monitors, which loses evidence.
2. **Decode each code generically.** Give the system (powertrain, body, chassis, network), whether it is generic or manufacturer specific, and the generic meaning for generic codes. For manufacturer-specific codes, say the definition must come from the service information and do not guess.
3. **Say what the code actually means.** State the condition the module detected, for example "the module saw a signal below its expected range" or "fuel correction reached its limit". Then say plainly that this points to a circuit or condition, not a part. A sensor circuit code can be the sensor, the wiring, a connector, the reference or ground, the module, or a genuine condition the sensor is correctly reporting.
4. **Find the lead code.** Prioritise in this order: low system voltage and power or ground supply codes, network communication (U) codes, then codes that describe a cause (for example lean or fuel delivery) before codes that describe an effect (for example misfire or catalyst efficiency). If timestamps or occurrence counters are available, the first code set is usually the best lead.
5. **Read the freeze frame.** Use it to say under what conditions the fault happened (cold or warm, idle or load, speed) and how to reproduce it. Point out what the fuel trims, load and temperature suggest, without claiming they prove a cause.
6. **List possible causes for the lead code.** Group them by circuit or condition: power, ground, signal, the component, the mechanical condition being measured, and the module. Rank by the evidence given. Suggest checking for technical service bulletins rather than citing any.
7. **Build the test plan in order.** Start with checks that apply to almost every code: battery and charging voltage, visible damage, connectors, grounds, and bulletins. Then live data under the freeze frame conditions, then pinpoint tests on the circuit (supply, ground, signal, voltage drop under load), then the component itself. For each test give what a pass and fail look like and say where a specification is needed from the service information.
8. **Define verification.** After any repair, clear codes, run the conditions or drive cycle needed for that monitor to complete, and confirm the code does not return and readiness is set.
9. **Self-check.** No step says "replace a part because of the code". Every replacement in the plan is preceded by a test that confirms it. No specification or manufacturer definition is invented.

## Output format

```markdown
**Codes recorded:** [code, status, module] (save freeze frame before clearing)

| Code | System | Generic or manufacturer | Meaning (what the module detected) |
|------|--------|-------------------------|------------------------------------|

**Lead code and why:** ...

**What the freeze frame tells us:** conditions, and how to reproduce

**Possible causes (circuit or condition, not part):**
| # | Area | Why it fits | Test | Pass / fail looks like | Spec needed? |

**Test order:** 1, 2, 3 ... with one line of reasoning

**Verify the repair:** monitor or drive cycle, recheck codes and readiness

**Stop and escalate if:** ...
```

## Example

**Input:** 2012 mid-size saloon, 2.5 petrol, automatic, 164,000 km. Engine light on, slightly rough idle. Codes: P0171 confirmed, P0174 confirmed, P0300 pending. Freeze frame for P0171: idle, 780 rpm, coolant 91 C, long term fuel trim bank 1 +19%, bank 2 +17%. Nothing replaced. Generic scan tool, smoke machine, multimeter.

**Output (abridged):**

**Lead code and why:** P0171 and P0174 (system too lean, bank 1 and bank 2). Both banks lean together points to something shared, such as unmetered air, the airflow measurement or fuel supply, rather than one injector. The pending P0300 (random or multiple cylinder misfire) is more likely an effect of the lean condition, so test the lean codes first.

**What the freeze frame tells us:** Set warm at idle with high positive trims. Compare trims at idle with trims at a steady 2,500 rpm. If they fall a lot at higher engine speed, that pattern often fits unmetered air, which has the biggest effect at idle. If they stay high or rise under load, look harder at fuel delivery or airflow measurement.

| # | Area | Why it fits | Test | Pass / fail looks like | Spec needed? |
|---|------|-------------|------|------------------------|--------------|
| 1 | Unmetered air (intake, vacuum hoses, crankcase ventilation) | Both banks, worst at idle | Smoke test the intake with the engine off | Fail: smoke escapes anywhere after the airflow sensor | No |
| 2 | Airflow measurement | Shared by both banks | Compare airflow reading with expected value for the engine size and speed; inspect sensor and intake | Fail: reading well below expected | Yes |
| 3 | Fuel supply | Shared by both banks | Fuel pressure and volume at idle and under load | Fail: below specification or drops under load | Yes |
| 4 | Exhaust leak before the oxygen sensors | Can make the mixture read lean | Inspect and listen at the manifold and joints | Fail: leak found upstream of a sensor | No |

**Test order:** 1, 4, 2, 3. Smoke and visual checks are quick and fit the idle pattern; pressure testing takes longer.

**Verify the repair:** clear codes, confirm trims return towards normal at idle and cruise, and let the fuel system monitor run to completion before handing back.

## Limits and safety

- A code is a starting point for testing. Never recommend replacing a part solely because a code names it.
- Do not invent manufacturer-specific code definitions, specifications, pin numbers or bulletin numbers. Send the user to the manufacturer's service information.
- Code definitions and emissions inspection rules vary by market and country. Check local requirements.
- Never suggest clearing codes, disabling monitors or altering emissions equipment to pass an inspection or hide a fault.
- Fuel system tests involve pressurised fuel. Airbag, braking and high-voltage system codes are safety critical. Follow the manufacturer's procedure and use a qualified technician.
- Do not paste customer names, phone numbers, addresses or full VINs into the assistant. Year, make, model and engine are usually enough.
