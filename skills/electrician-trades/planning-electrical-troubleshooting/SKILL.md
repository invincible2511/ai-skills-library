---
name: planning-electrical-troubleshooting
description: Builds a safety-first troubleshooting plan for an electrical fault such as a tripping breaker, dead circuit or flickering lights, for a qualified electrician. Use when a licensed electrician or supervised apprentice has a fault on a domestic or light commercial installation, such as nuisance tripping, an RCD, GFCI or AFCI that will not reset, a dead socket or outlet, lights flickering or dimming, and wants an ordered plan covering safe isolation, tests and likely causes.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Planning electrical troubleshooting

Helps a qualified electrician turn a fault report into an ordered plan: what to find out first, how to isolate safely, which tests to run in what order, and what the results point to. The plan assumes the person doing the work is competent and authorised under their local rules.

## When to use

- A circuit breaker, fuse, RCD, GFCI, AFCI or combined device trips and the cause is not obvious.
- A circuit, socket outlet or light is dead without anything tripping.
- Lights flicker or dim, on one circuit or across the building.
- An apprentice needs a structured plan to work through with their supervisor.

## When not to use

- If the user is a homeowner or anyone not qualified for electrical work. Stop at the safe actions in step 1 and recommend a licensed electrician.
- For faults on the supply side of the meter or service head. Those belong to the network operator or utility.
- For high-voltage, large industrial, or arc flash rated equipment beyond the user's training and their employer's procedures.
- For solar PV, battery storage or EV charging equipment without the specific training and the manufacturer's instructions; these can stay live after the main supply is off.

## Inputs to ask for

Ask for anything missing, and confirm the user's role before giving test procedures.

1. The user's role: licensed electrician, apprentice under supervision, or other.
2. Country or region, so terms and test methods match local wiring rules.
3. Installation type and age: domestic, commercial, supply arrangement (single phase, split phase, three phase), earthing system if known.
4. The symptom in detail: which device trips, how fast (instantly on reset, after minutes, randomly), what is dead, which lights flicker and when.
5. What is on the affected circuit, and what was running or switched on when it happened.
6. Pattern: weather, time of day, after recent work, after a new appliance, after drilling or fixing into walls.
7. Signs of damage: burning smell, heat, discolouration, buzzing, scorch marks, water ingress.
8. Test equipment available: two-pole voltage tester and proving unit, multifunction or insulation resistance tester, clamp meter, thermal camera.

## Steps

1. **Screen the user and the risk.** If the user is not qualified, tell them to stop and call a licensed electrician. The only actions to suggest are non-invasive: unplug appliances on the circuit, try resetting the device once, and do not reset again if it trips straight away. If there is burning smell, smoke, heat, sparking, water near electrics or anyone has had a shock, tell them to keep clear, switch off at the main switch only if it is safe to reach, and call an electrician or the emergency number.
2. **Gather information before opening anything.** Use the inputs to narrow the fault to a circuit and a pattern. The trip speed and the device type usually tell you more than the first test.
3. **Plan safe isolation.** Identify the circuit and every possible source: other circuits sharing a neutral, borrowed neutrals, generators, PV, batteries, UPS units and stored charge in capacitors. Isolate, lock off and tag. Prove dead using prove, test, prove: check the tester on a known source, test all conductor combinations, then check the tester again. Treat it as live until proven dead. See [safe-isolation-checklist.md](safe-isolation-checklist.md).
4. **Start with non-invasive checks.** Visual inspection at the consumer unit or panel and accessible accessories, smell, signs of heat. Load survey: what is connected, and whether the trip follows one appliance. On energised equipment, a thermal camera or clamp meter only within the employer's live working rules and with appropriate PPE.
5. **Split the circuit.** Disconnect loads and divide the circuit at accessible points to locate the faulty section, testing each section dead. This is faster than testing every accessory.
6. **Choose dead tests by symptom.** Insulation resistance for instant trips and earth leakage, with sensitive electronic equipment and surge protection disconnected first. Continuity of line, neutral and protective conductors for dead circuits and open connections. Polarity after any disturbance. Use the test voltages and acceptance values from local rules and the instrument manual; do not state them from memory.
7. **Use live tests only when needed.** Voltage under load, voltage drop and current draw for flicker and overload. Only where the employer's procedure allows, with meters rated for the location and suitable PPE.
8. **Interpret results against likely causes.** Use the fault patterns below as a starting point, then say which result rules each cause in or out.


    | Symptom | Common causes to consider |
    |---------|---------------------------|
    | Trips instantly on reset, all loads unplugged | Short circuit or earth fault in fixed wiring or an accessory; cable damaged by a fixing |
    | Trips only with one appliance connected | Fault in that appliance or its flex |
    | Trips after running for a while | Overload, a loose connection heating up, or a failing device |
    | RCD or GFCI trips randomly or in wet weather | Moisture in outdoor or bathroom accessories, an appliance with leakage, a neutral to earth fault, shared or borrowed neutrals, combined leakage of many electronic loads |
    | AFCI or arc fault device trips | Loose connection, damaged cable, shared neutral, some appliance types; check the manufacturer's guidance |
    | Dead circuit, nothing tripped | Open connection at a terminal, splice or upstream accessory; a tripped device feeding downstream outlets; blown fuse |
    | Flicker on one circuit | Loose connection on that circuit, dimmer and lamp or driver mismatch |
    | Flicker or dimming across the building, worse when large loads start | Voltage drop on the supply, loose main connections, or a lost or loose supply neutral (treat as urgent and involve the network operator) |

9. **Define stop points.** Stop and escalate for supply-side faults, a suspected lost or loose supply neutral, signs of overheating behind walls, damaged cable in inaccessible places, or anything beyond the user's competence.
10. **Verify and record.** After the repair, re-run the relevant tests, confirm protective devices operate correctly where testing is required, and record results on the forms local rules require.

## Output format

```markdown
**Safety note:** who should do this work; immediate hazards

**Fault summary:** device, trip behaviour, circuit, pattern

**Sources to isolate:** [circuits, shared neutrals, other supplies]

**Plan:**
| # | Check or test | Dead or live | What it tells you | Result points to |
|---|---------------|--------------|-------------------|------------------|

**Likely causes (ranked):** ...

**Stop and escalate if:** ...

**Record:** tests, results, repair, re-test
```

## Example

**Input:** Licensed electrician, domestic, single phase. RCD protecting the kitchen and the garden circuit trips most mornings after rain. Resets fine. No smell or heat. Outdoor socket and two garden lights added three years ago. Multifunction tester available.

**Output (abridged):**

**Fault summary:** RCD trips intermittently, linked to rain, resets normally. The pattern fits moisture-related earth leakage rather than a hard fault.

| # | Check or test | Dead or live | What it tells you | Result points to |
|---|---------------|--------------|-------------------|------------------|
| 1 | Inspect outdoor socket, light fittings and junction boxes for water, damaged seals or condensation | Dead | Visible water ingress | Seal or replace the fitting |
| 2 | Disconnect garden circuit, test whether trips stop | n/a | Splits kitchen from garden | Fault on the disconnected side |
| 3 | Insulation resistance on the garden circuit, sensitive equipment disconnected, ideally when wet | Dead | Leakage to earth | Low value: section the circuit to find it |
| 4 | Check for shared or borrowed neutrals between the two circuits | Dead | Neutral-earth faults trip RCDs | Wiring correction |

**Stop and escalate if:** the fault is in buried cable that cannot be reached without excavation, or other circuits show similar results.

## Limits and safety

- For licensed electricians and supervised apprentices only. Anyone else should stop and call a licensed electrician.
- Work dead wherever possible. Live testing only where justified under the employer's procedures and local rules, with rated equipment and PPE.
- Wiring rules, test methods, acceptance values, terminology and notification requirements vary by country and region. Local code governs; do not treat any value in a general plan as authoritative.
- Never suggest bypassing, bridging or uprating a protective device to stop it tripping. The device is usually doing its job.
- This is a planning aid. It does not replace on-site judgement, the equipment manufacturer's instructions or the employer's safe system of work.
- Do not paste customer names, addresses or photos showing identifying details into the assistant.
