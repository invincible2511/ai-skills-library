---
name: explaining-repairs-to-customers
description: Turns a technician's findings into a plain explanation for the vehicle owner, sorted by urgency, with honest options and the shop's own prices. Use when a service advisor or technician needs to explain an inspection result, diagnosis, repair estimate, multi-point check or declined work to a customer by phone, text, email or at the counter, without jargon, scare tactics or upselling pressure.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Explaining repairs to customers

Helps a service advisor or technician turn workshop findings into something a non-technical customer can understand and decide on. The customer should leave knowing what was found, how urgent it is, what their options cost, and that the decision is theirs.

## When to use

- A diagnosis or inspection is done and the customer needs a call, text or email explaining it.
- An estimate has several lines and the customer needs help seeing which matter now and which can wait.
- A customer has declined work and the advisor wants a clear, neutral record of what was explained.
- A technician's notes are full of jargon and need translating before they go to the front desk.

## When not to use

- Before the vehicle has been tested. Do not explain a fault that is only suspected as if it were confirmed.
- To produce prices. All prices, labour times and part options must come from the shop's own estimate.
- To persuade a customer into work they have not asked for, or to argue with a customer who has decided.
- For disputes, complaints or legal claims about a previous repair. Those need the shop owner and, where relevant, proper advice.

## Inputs to ask for

Ask for anything missing. If prices are missing, leave clear placeholders rather than filling them in.

1. Vehicle: year, make, model, mileage. No owner details are needed.
2. The customer's original concern, in their words.
3. Findings, one per line: what was inspected or tested, the result, and any measurement with the limit it was compared against.
4. The technician's urgency call for each finding (safety now, soon, can wait), if they gave one.
5. The shop's estimate: price per option, labour, parts choices offered, diagnostic fees, and how long prices are held.
6. How it will be delivered: phone script, text message, email or printed summary.
7. Anything known about the customer's priorities (budget, keeping the car long term, selling soon), if they shared it.

Use [plain-language-phrasebook.md](plain-language-phrasebook.md) for everyday wording of common components and urgency levels.

## Steps

1. **Separate confirmed from suspected.** Mark each finding as confirmed by a test or measurement, or as needing further diagnosis. Never present a suspicion as a fact. If more testing is needed, say what it would show and use the shop's diagnostic fee if one was given.
2. **Sort by urgency, using the technician's judgement.** Use three groups: safety now (should not be driven, or should be fixed before normal use), recommended soon (worn or failing, likely to get worse or cause other damage), and can wait (monitor and recheck). Do not move an item to a more urgent group than the technician did. If no urgency was given, ask rather than guess.
3. **Lead with the answer to their concern.** Start with whatever the customer came in for: found or not found, and what caused it. Other findings come after.
4. **Explain each item in four short parts.** What the part does (one sentence, no jargon), what was found (the evidence, including the measurement and the limit if available), why it matters (the realistic consequence, not the worst case), and what happens if it is left.
5. **Give real options with trade-offs.** For each item list what the shop actually offers: repair now, a lower-cost part choice if offered, a partial repair if it is genuinely safe, monitor and recheck, or decline. State the trade-off of each in plain terms (cost, how long it lasts, risk). Use only the shop's prices. Where a price is missing write `[PRICE FROM ESTIMATE]`.
6. **Only mention combined labour when it is real.** If doing two jobs together genuinely saves labour, say so and give the shop's figures. Do not use "while we are in there" as pressure.
7. **Make the decision theirs.** Close with a plain summary of the choices and an invitation to ask questions. No deadlines that are not real, no "most people do this", no fear language.
8. **Fit the channel.** Phone: a short script with pauses for questions. Text: three or four lines, the most urgent item first, and an offer to call. Email or printed: the full structure below.
9. **Self-check before sending.** Every price traces to the estimate. Every claim traces to a finding. Urgency matches the technician. Every technical word is explained or removed. Nothing promises an outcome the shop has not guaranteed.

## Output format

```markdown
**About your [VEHICLE] ([MILEAGE])**

**What you asked us to look at:** [concern]. [What we found, or that we could not find a fault, and what we did.]

**Needs attention before you drive it normally** (safety)
- [Item]: what it does / what we found / why it matters / your options and prices

**Recommended soon**
- [Item]: ... / what to watch for in the meantime

**Can wait, we will keep an eye on it**
- [Item]: what we saw and when we suggest rechecking

**Your options at a glance**
| Option | What it covers | Price (from our estimate) | Trade-off |
|--------|----------------|---------------------------|-----------|

**Next step:** what you need to tell us, and how long these prices are held

[If declined] **Noted:** We explained [item] on [date]. You chose not to go ahead today.
```

## Example

**Input:** 2015 family estate, 118,000 km. Customer concern: squeal when braking. Findings: front pads 2 mm (shop minimum 3 mm), front discs below minimum thickness, confirmed by measurement; rear pads 6 mm; slight oil seep at the rocker cover gasket, no drips; wiper blades smearing. Technician: front brakes safety now, oil seep can wait, wipers soon. Estimate: front pads and discs 410.00; wiper blades 38.00; rocker cover gasket 260.00. Delivery: email.

**Output (abridged):**

**What you asked us to look at:** The squeal is coming from the front brakes. The pads have worn down to 2 mm, below the 3 mm minimum we work to, and the squeal is the built-in wear warning.

**Needs attention before you drive it normally**

- Front brake pads and discs: the pads press on the discs to slow the car. Both are worn past their limits, which we measured. Left as they are, braking distances get longer and the pads can wear through to metal, which damages the discs further. Option: replace front pads and discs, 410.00.

**Recommended soon**

- Wiper blades: they are smearing, which cuts visibility in rain. 38.00, or you can fit your own.

**Can wait, we will keep an eye on it**

- A small oil seep from the gasket on top of the engine. It is not dripping and not affecting oil level. We suggest rechecking at your next service. If it gets worse, the repair is 260.00.

**Next step:** Let us know whether you would like the front brakes done. These prices are held for [DAYS FROM SHOP].

## Limits and safety

- Prices, labour times, part options and warranty terms come only from the shop. The assistant must not estimate, round or "typical" them.
- Do not overstate urgency or use fear to drive a sale. Do not understate a genuine safety issue to avoid an awkward conversation either.
- Rules on estimates, written authorisation before extra work, and records of declined safety work vary by country and region. Follow the shop's procedure and local consumer rules.
- This is a communication aid. It does not replace the technician's diagnosis or the manufacturer's service information.
- Do not criticise a previous repairer without evidence. Describe what was found, not who caused it.
- Do not paste customer names, phone numbers, addresses, registration plates or full VINs into the assistant. Add them in the shop's own system afterwards.
