---
name: writing-customer-quotes
description: Writes a clear job quote from a tradesperson's own scope and prices, with inclusions, exclusions, assumptions, permits, timeline, payment terms and validity. Use when an electrician, plumber, joiner, heating engineer or other trades professional needs to turn site notes, a price breakdown or a rough estimate into a written quote, estimate or proposal for a customer, or to tidy an existing quote so the scope and terms cannot be misread.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing customer quotes

Helps a tradesperson turn their site notes and prices into a written quote a customer can understand and accept. A good quote prevents arguments later: it says exactly what is included, what is not, what was assumed, and what happens if something changes.

## When to use

- After a site visit, to write up the quote from notes and a price breakdown.
- To rewrite a short or vague quote so the scope is unambiguous.
- To add exclusions, assumptions and terms to a quote that only has a price.
- To prepare options (for example a basic and an upgraded specification) the customer can choose between.

## When not to use

- To work out prices, labour rates, material costs or margins. The assistant must use only the figures the user gives.
- To decide what the local code requires for the job. The tradesperson determines that; the quote only records it.
- To draft a full construction contract or terms and conditions for a large project. Use a standard form contract or get legal advice.
- To answer a dispute about an existing quote. That needs the original documents and, if serious, advice.

## Inputs to ask for

Ask for anything missing. Never fill a gap with an invented figure; use a clear placeholder.

1. Business details the quote needs (name, licence or registration number where local rules require it). These are added by the user, not invented.
2. The job: location type, what the customer asked for, and the site notes.
3. Scope of work, item by item, as the tradesperson intends to do it.
4. Prices: per item or lump sum, labour and materials split if the user wants it shown, tax treatment, and any provisional sums or allowances.
5. Permits, notifications or inspections the tradesperson knows are needed, and who arranges and pays for them.
6. Timeline: earliest start, expected duration, dependencies such as other trades or material lead times.
7. Payment terms: deposit, stage payments, final payment, due dates, methods.
8. Validity period, warranty or guarantee offered, and how variations are handled.
9. Whether this is a fixed price or an estimate. The legal difference varies by country, so the user should say which they mean.

Use [common-exclusions-and-assumptions.md](common-exclusions-and-assumptions.md) to prompt the user for items they may have forgotten.

## Steps

1. **Confirm the numbers come from the user.** List every price you will use. If any line has no price, insert `[PRICE]` and flag it. Never estimate, round up or suggest a "typical" price.
2. **Write the scope in plain words.** Describe what the customer will have at the end, then the work item by item. Name quantities and locations ("supply and fit 6 double sockets in the kitchen at worktop height") rather than vague phrases ("kitchen electrics").
3. **State what is included.** Materials, labour, removal of waste, testing and certification, making safe, and anything else the user confirms.
4. **State what is excluded.** Use the user's exclusions and offer the checklist for any they missed. Typical gaps are making good and decorating, work found to be needed once hidden areas are opened, and supply or utility charges. Only include what the user confirms.
5. **State the assumptions.** The conditions the price relies on: access, working hours, condition of existing installation, the customer clearing the area, power and water available. Say what happens if an assumption turns out wrong.
6. **Record permits and inspections.** Include only what the tradesperson has identified, with who arranges it and whether the fee is included. If the user is unsure what is required, flag it for them to check with the local authority; do not assert a requirement.
7. **Set out variations.** Changes requested by the customer or found on site are priced and agreed in writing before the extra work starts.
8. **Give the timeline and payment terms.** Use the user's figures. Make dependencies visible ("start date subject to materials delivery").
9. **Add validity and acceptance.** How long the price holds, and how the customer accepts (signature, written reply). Leave space for both parties.
10. **Check the arithmetic and wording.** Show the total calculation so the user can check it. Remove ambiguous words such as "approximately" from fixed prices, "etc." from scope, and "standard" without a definition.

## Output format

```markdown
**Quote [REFERENCE]** | Date: [DATE] | Valid until: [DATE]
Prepared for: [CUSTOMER, added by user] | Site: [ADDRESS, added by user]

**Summary:** one or two sentences on what the job delivers. Price type: [fixed price / estimate].

**Scope of work**
1. ...

**Included:** ...
**Not included:** ...
**Assumptions:** ... If these change, we will [process].
**Permits and inspections:** [what, who arranges, fee included or not]

**Price**
| Item | Amount |
|------|--------|
| Subtotal | |
| Tax [as applicable] | |
| Total | |

**Timeline:** start, duration, dependencies
**Payment terms:** deposit, stages, final, methods
**Changes to the work:** agreed and priced in writing before work starts
**Guarantee:** [as offered by the business]

**Acceptance:** signature and date lines for both parties
```

## Example

**Input:** Electrician. Kitchen refit: 6 new double sockets, 4 downlights, 1 extractor fan connection, cooker circuit, testing and certificate. Excludes consumer unit or earthing upgrades. Lump sum 1,850.00 plus tax. Customer's builder does plastering. Notification to the local authority needed, electrician arranges, fee included. Start week of [DATE], 3 days. Deposit 25 percent, balance on completion within 7 days. Valid 30 days.

**Output (abridged):**

**Summary:** Electrical installation for the new kitchen. Price type: fixed price, subject to the assumptions below.

**Scope of work**

1. Supply and fit 6 double sockets above the worktop in the positions agreed on site.
2. Supply and fit 4 downlights with a wall switch by the door.
3. Connect the extractor fan supplied by the kitchen fitter.
4. Install a dedicated cooker circuit from the consumer unit to a cooker connection point.
5. Test the new work and issue the certificate required locally.

**Not included:** plastering, making good and decorating (by your builder); supply of the extractor fan and cooker; any upgrade to the existing consumer unit or earthing if testing shows it is needed, which would be quoted separately before any work.

**Assumptions:** walls and ceilings open or accessible during first fix; existing installation in a condition that allows the new circuits to be connected. If not, we will stop, explain and quote before continuing.

**Price:** 1,850.00 plus tax at the applicable rate. Total [CALCULATE WITH CURRENT TAX RATE].

## Limits and safety

- Every price, rate, fee and percentage comes from the user. The assistant must not invent or suggest figures.
- Do not state code, permit or inspection requirements the user has not given. These vary by country, region and job type; the tradesperson must confirm them locally.
- Consumer law on quotes versus estimates, cancellation rights, deposits and required business details varies by country. This is not legal advice; check local rules or a trade association.
- Do not promise outcomes, dates or guarantees the business has not offered.
- Do not paste customer names, addresses or contact details into the assistant. Add them to the final document yourself.
