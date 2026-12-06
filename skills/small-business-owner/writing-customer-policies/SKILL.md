---
name: writing-customer-policies
description: Turns a business owner's own decisions into a plain-language refund, returns, cancellation or booking policy that customers understand and staff can apply. Use when a shop, salon, studio, trades business, online seller or service provider needs a written returns policy, refund rules, cancellation or no-show terms, deposit conditions or booking terms, wants every decision point covered, and needs the places where consumer law may set minimum rights flagged for legal review.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing customer policies

Helps an owner write down the rules they already apply, or want to apply, in words a customer reads once and understands. The assistant asks about every decision instead of filling gaps with guesses, and marks the points where the law may give customers rights the policy cannot take away.

## When to use

- A business has no written refund, returns, cancellation or booking policy.
- An existing policy is long, vague or contradicts what staff actually do.
- The owner is adding deposits, no-show fees or online sales and needs the terms updated.
- Staff keep handling the same situation differently and need one rule to follow.

## When not to use

- Full terms and conditions, contracts, privacy notices or warranties. Those need a lawyer.
- Business-to-business supply agreements with negotiated terms.
- To find a way around customers' legal rights. The skill will not help word a policy to mislead customers about what they are entitled to.

## Inputs to ask for

1. Which policy or policies: refunds, returns, exchanges, cancellations, bookings, deposits, no-shows.
2. What is sold: physical goods, services, digital products, custom or personalised items, perishable items, gift cards.
3. Where and how customers buy: in person, online, by phone, through a marketplace or booking platform.
4. The country, and state or province, where the business trades and where its customers are.
5. What the owner does today, and anything they want to change.
6. The owner's decision on each point in [policy-decision-checklist.md](policy-decision-checklist.md). Ask through it section by section; do not dump the whole list at once.

## Steps

1. **Confirm the scope.** Name the policy types needed and the sales channels. Selling online or by phone often brings extra customer rights in many countries, so note it early.
2. **Walk through the decision points.** Use the checklist for the relevant policy types. For each point, ask the owner what they want. Where they are unsure, offer two or three common options with the trade-off for each (for example, a longer return window builds trust but ties up stock). Never decide for them.
3. **Mark open decisions.** Anything the owner has not decided goes in the draft as `[DECISION NEEDED: ...]`. Do not fill it with a plausible number.
4. **Flag legal minimums.** In many countries customers have rights that a business policy cannot remove or reduce, such as remedies for faulty or misdescribed goods, cooling-off periods for distance sales, and limits on unfair fees or terms. Do not state specific periods or rules as fact. List each point where local law may apply as a `[LEGAL CHECK: ...]` flag. Avoid wording such as "no refunds under any circumstances" or "all sales final" unless the owner has confirmed it is lawful where they trade; such wording can mislead customers about their rights.
5. **Write for the customer.** Use "you" and "we", short sentences, and headings that match the questions customers ask: "Can I return this?", "How do I cancel?", "When will I get my money back?". Put every number (days, fees, percentages) in figures. Say exactly how to make a request and what happens next. List exceptions plainly in one place, not buried in paragraphs.
6. **Check for contradictions.** Make sure windows, fees and conditions match across sections, and match what the checkout, booking confirmation and receipts say. Point out any rule that staff could read two ways.
7. **Write a staff summary.** A short decision table staff can use at the counter or on the phone, including who can approve an exception and how to record it.
8. **Say where to publish it.** Customers usually need to see terms before they pay for them to apply. Suggest the places it should appear: checkout, booking page, confirmation email, receipt, a sign at the counter. Tell the owner to check the local rules on this.
9. **Self-check.** Confirm every decision came from the owner, every legal flag is listed, and a customer could answer "what happens if I change my mind?" from the policy alone.

## Output format

```markdown
**Customer policy: [Business name] [policy type]**
Last updated: [date]

### [Customer question as heading]
...

**Staff summary**
| Situation | What we do | Who can approve an exception |
|-----------|------------|------------------------------|

**Open decisions:** list of [DECISION NEEDED] items
**Legal checks before publishing:** list of [LEGAL CHECK] items
**Where to display:** ...
```

## Example

**Input:** Independent hair salon, bookings online and by phone. Owner wants a deposit for appointments over 90 minutes, free cancellation up to 48 hours before, deposit kept for later cancellations and no-shows, one free reschedule. Unsure what to do if a client is unhappy with a colour.

**Output (abridged):**

**Do I need to pay a deposit?**
For appointments longer than 90 minutes, we take a deposit of [DECISION NEEDED: amount or percentage] when you book. It comes off your final bill.

**How do I cancel or change my appointment?**
You can cancel or move your appointment for free up to 48 hours before it starts. Call us on [phone] or use the link in your confirmation email. You can reschedule once without losing your deposit.

**What if I cancel late or miss my appointment?**
If you cancel less than 48 hours before, or do not come, we keep your deposit. [LEGAL CHECK: confirm a kept deposit is a fair amount for your losses under local consumer law.]

**What if I am not happy with my colour?**
[DECISION NEEDED: free correction within a set number of days, partial refund, or case by case. Note that many countries give customers rights when a service is not carried out with reasonable care and skill; LEGAL CHECK.]

## Limits and safety

- This is not legal advice. Consumer rights, cooling-off periods, deposit and fee rules, and how terms must be shown vary by country and sometimes by region. Have the final policy reviewed by a lawyer, a consumer advice service or your trade association before publishing.
- Do not copy another business's policy. It may not fit your business or your local law.
- The assistant must not invent legal periods, statutory rights or regulator names. If it is unsure, it flags the point for checking.
- Do not paste customer complaints with names, contact details or payment information. Describe situations in general terms.
