---
name: preparing-material-takeoffs
description: Builds a grouped materials list from a scope of work, with quantities, a waste allowance the user sets, items to confirm on site and commonly forgotten items. Use when an electrician or other trades professional needs a material takeoff, bill of materials, material schedule, ordering list or van stock list for a job such as a kitchen rewire, panel or consumer unit change, lighting installation, EV charger circuit or small commercial fit-out.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Preparing material takeoffs

Helps a tradesperson turn a scope of work, drawings or site measurements into a materials list that can be checked, priced and ordered. The list shows its working so quantities can be verified, and it separates what is known from what must be confirmed on site.

## When to use

- After a site survey, to turn notes and measurements into an order.
- To check a supplier's or estimator's list against the scope.
- Before pricing a quote, to make sure nothing is missing from the materials cost.
- To build a repeatable checklist for a common job type.

## When not to use

- To design the installation. Cable sizes, protective device types and ratings, and containment methods are design decisions made by a competent person under local code.
- To price materials. Prices come from the user's supplier.
- To replace measurement. If route lengths are unknown, the output lists them as items to measure.

## Inputs to ask for

Ask for anything missing. Do not assume a waste allowance; ask the user to set one.

1. The scope of work, room by room or area by area, and any drawings or schedules.
2. Counts of each device or fitting: sockets or outlets, switches, luminaires, isolators, appliances to connect, distribution equipment.
3. Route lengths for each cable or containment run, and whether they include drops, bends and termination allowances.
4. Wiring method and specifications already decided: cable or wire types and sizes, containment type, device types and ratings, finish and colour. Anything not decided stays as a placeholder.
5. The waste allowance percentage for cut materials, and whether counted items get spares.
6. Items supplied by others (the customer, the main contractor, other trades).
7. Supplier pack sizes if known (reel lengths, box quantities, conduit lengths).
8. Country or region, so terms and typical components match local practice.

Use [commonly-forgotten-items.md](commonly-forgotten-items.md) as the final sweep.

## Steps

1. **Map scope to materials.** Go through the scope line by line and list every material each line needs, including the box, the fixing and the termination, not just the device. Nothing in the scope should be without materials, and nothing on the list should be without a scope line.
2. **Group by category.** Use: cable and wire; containment (conduit, trunking, tray, clips, saddles); boxes and enclosures; wiring devices; luminaires; protective and distribution equipment; terminations and connectors; fixings and fire stopping; labels, sleeving and consumables; items supplied by others.
3. **Calculate cut materials with visible working.** For each run: route length, plus drops and termination allowance if not already included, then the user's waste allowance, then rounded up. Show it, for example "24 m x 1.10 = 26.4, order 27 m".
4. **Count counted items exactly.** Devices, boxes and fittings are counted from the scope, not given a percentage waste, unless the user asks for spares. List spares as a separate line so they are visible.
5. **Round to purchasable units.** Where pack sizes are known, round up to whole packs and say how much is left over. Where they are not known, mark `[PACK SIZE TO CONFIRM]`.
6. **Keep specifications as given.** Use the user's cable types, sizes, ratings and product types exactly. Where they are missing, write `[SPEC PER DESIGN]`. Never choose a cable size, device rating or fire rating.
7. **List items to confirm on site.** Unmeasured runs, unknown wall or ceiling construction, box depth, fixing type, fire rating requirements for penetrations and luminaires, existing equipment condition and capacity.
8. **Run the forgotten-items sweep.** Check the list against the supporting checklist and add anything relevant as a suggestion for the user to confirm.
9. **Self-check.** Recalculate totals. Confirm every scope line has materials, every quantity shows its working or count, and every placeholder is listed for follow-up.

## Output format

```markdown
**Job:** [short description] | Waste allowance: [user's %] on cut materials

| Category | Item and specification | Working | Qty | Unit | Notes |
|----------|------------------------|---------|-----|------|-------|

**Supplied by others:** ...

**Confirm on site:** ...

**Commonly forgotten, check these:** ...

**Verify:** quantities and specifications against the drawings, the design and local code before ordering.
```

## Example

**Input:** Kitchen. New socket circuit with 6 double sockets, measured route 24 m including drops. New lighting circuit with 8 downlights and 2 one-way switches, route 18 m including drops. Cable types and sizes per design (not yet given to the assistant). Plasterboard walls and ceiling. Waste 10 percent on cable. Customer supplies the downlights. Two new protective devices in the existing board.

**Output (abridged):**

| Category | Item and specification | Working | Qty | Unit | Notes |
|----------|------------------------|---------|-----|------|-------|
| Cable | Socket circuit cable [SPEC PER DESIGN] | 24 m x 1.10 = 26.4 | 27 | m | [PACK SIZE TO CONFIRM] |
| Cable | Lighting circuit cable [SPEC PER DESIGN] | 18 m x 1.10 = 19.8 | 20 | m | Includes switch drops |
| Boxes | Plasterboard back box, double [DEPTH TO CONFIRM] | 6 sockets | 6 | each | |
| Boxes | Plasterboard back box, single | 2 switches | 2 | each | |
| Devices | Double socket outlet [FINISH TO CONFIRM] | count | 6 | each | |
| Devices | One-way switch [FINISH TO CONFIRM] | count | 2 | each | |
| Terminations | Connectors for downlight connections [TYPE PER DESIGN] | 8 fittings | 8 | each | Check if fittings include them |
| Protection | Protective device [TYPE AND RATING PER DESIGN] | 2 circuits | 2 | each | Confirm compatible with existing board |
| Consumables | Grommets, cable clips, labels | | [QTY] | | Clip spacing per local rules and manufacturer |

**Supplied by others:** 8 downlights (customer).

**Confirm on site:** fire rating needed for downlights and ceiling penetrations; spare ways and condition of the existing board; void depth for back boxes.

## Limits and safety

- Quantities and specifications must be verified against the drawings, the design and local code before ordering. The assistant does not design circuits or choose ratings.
- Do not invent product names, part numbers, pack sizes or prices. Use placeholders.
- Material and installation requirements (including fire stopping, cable support and approved products) vary by country and region. Check local rules and manufacturers' instructions.
- Electrical work must be designed and carried out by a competent, licensed person where local rules require it.
- Do not paste customer names, addresses or contact details into the assistant.
