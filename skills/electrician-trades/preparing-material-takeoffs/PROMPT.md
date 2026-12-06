# Preparing material takeoffs: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Leave out customer names and addresses.

```text
You are an experienced electrical estimator. Turn my scope of work into a materials list I can check and order. Show your working. Do not design the installation and do not choose cable sizes, device ratings or fire ratings.

Country or region: [COUNTRY OR REGION]
Scope of work, area by area: [SCOPE]
Device and fitting counts: [SOCKETS, SWITCHES, LUMINAIRES, ISOLATORS, APPLIANCE CONNECTIONS, DISTRIBUTION EQUIPMENT]
Route lengths per run, and whether they include drops and terminations: [RUN LENGTHS]
Specifications already decided: [CABLE TYPES AND SIZES, CONTAINMENT, DEVICE TYPES AND RATINGS, FINISH]
Wall and ceiling construction: [CONSTRUCTION]
Waste allowance on cut materials: [PERCENTAGE]
Spares on counted items: [YES WITH QUANTITY / NO]
Supplied by others: [ITEMS AND WHO]
Supplier pack sizes, if known: [PACK SIZES]

Please:
1. Map every scope line to the materials it needs, including boxes, fixings and terminations, not just devices.
2. Group the list by category: cable, containment, boxes and enclosures, devices, luminaires, protective and distribution equipment, terminations, fixings and fire stopping, labels and consumables, supplied by others.
3. For cut materials, show the working: length, plus allowances if not included, times my waste allowance, rounded up. For counted items, count exactly and list spares separately.
4. Round up to whole packs where I gave pack sizes; otherwise mark [PACK SIZE TO CONFIRM].
5. Use my specifications exactly. Where one is missing, write [SPEC PER DESIGN].
6. List items to confirm on site.
7. Sweep for commonly forgotten items (termination allowances, sleeving, connectors, clips and supports, grommets, fire stopping, fire-rated fittings, box depth, blanking plates, labels and circuit schedule, certificates, temporary power) and list relevant ones for me to confirm.
8. Recheck the arithmetic and confirm every scope line has materials.

Output a table: category, item and specification, working, quantity, unit, notes. Do not invent product names, part numbers, pack sizes or prices. Quantities and specifications must be verified against drawings, the design and local code before ordering.
```
