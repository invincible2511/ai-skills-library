---
name: planning-business-travel
description: Plans a work trip around fixed meetings, budget and travel policy, with an itinerary, options compared and a checklist of bookings and documents. Use when an administrator, assistant or traveller has to arrange a business trip, plan flights, trains and hotels around meetings, prepare an itinerary for a manager, or replan a trip when something changes.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Planning business travel

Turns a traveller's fixed meeting times, addresses, budget and travel policy into an itinerary worked backwards from the meetings, a like-for-like comparison of options and a checklist of what to book, verify and carry. The assistant builds the plan and the list of things to look up; it never states a live price, timetable or entry rule as fact.

## When to use

- Arranging a work trip around meetings, site visits or a conference with fixed times and addresses.
- Comparing flights, trains and hotels on door-to-door time and total cost, not just the headline fare.
- Preparing a one-page itinerary for the traveller, a manager or a host.
- Replanning a trip when a meeting moves, a service is cancelled or the traveller is delayed.
- Checking that approvals, bookings and documents are in place before departure.

## When not to use

- Planning leisure, family or holiday travel. Ask for a leisure travel planner instead.
- Giving visa, immigration or safety advice, or judging whether a trip is safe. The traveller checks official government guidance and, where needed, asks the company's travel or security team.
- Booking, paying for or cancelling travel. The assistant prepares the plan; the traveller or a named booker uses the company booking tool or carrier.
- Approving expenses or deciding policy exceptions. Route those to the approver named in the policy.
- Arranging group or event travel for many people; the dependencies need a different plan.

## Inputs to ask for

Before asking anything, remind the user not to paste passport numbers, dates of birth, payment card details, loyalty numbers, home addresses, health details or other personal and confidential data. Use placeholders such as [PASSPORT SURNAME] and [BOOKING REF]. Ask for the traveller's needs once and record only the practical arrangement. Where a rule differs by country or company, ask for the policy or tell the user to check.

1. Fixed points: each meeting date, start and end time, address, time zone and whether it can move.
2. Trip edges: home or office departure point, earliest allowed departure, latest return, and preferred travel dates.
3. Budget and policy: total budget and currency, class allowed, preferred carriers and hotel grade, advance booking rule, and who must approve before booking.
4. Traveller needs, asked once: seat, baggage, food, and any access need. Record only the agreed practical arrangement and who arranges it, never the reason or any medical detail. Name loyalty programmes without pasting numbers; the booker enters them in the booking tool.
5. Buffer the traveller agrees to: before meetings at an unfamiliar venue, at security or border control, on arrival day, and between venues.
6. Documents already held: nationality and passport expiry as a placeholder date, any visas held, and the exact name to appear on tickets, checked against the passport by the traveller. Never ask for the passport number.
7. Bookings or arrangements already made, with confirmation references as placeholders.

## Steps

1. **Fix the points that cannot move.** List each meeting in local time with its UTC offset, including the calendar date. Flag any meeting that crosses midnight or falls near a clock change, so the traveller does not lose an hour or arrive on the wrong day.
2. **Work backwards from each fixed point.** Calculate, in order: arrive-by time, transfer time from the previous place, border or security time where the journey crosses one, and the agreed buffer. Then the leave-by time. Show the arithmetic so the traveller can check it.
3. **Build whole journeys, door to door.** For each option, chain home to station or airport, check-in or security, the main leg, and transfer to the hotel or first venue. Convert every time to local time at that point, and show the time zone difference in the heading.
4. **Compare like with like.** Include overnight hotel nights needed, bags and seat fees, and local transfers in the total cost. Rate risk honestly: last connection of the day, tight change, single daily service, and whether a missed leg leaves a viable later option.
5. **List what must be looked up and where.** The assistant cannot see live prices, timetables, seat maps or visa rules. For each unknown, state the question and the source to use: carrier or operator site, official government entry site, company booking tool, or hotel direct. Never state a price, flight number or entry rule as fact; write [FARE TO CONFIRM] or [ENTRY RULE TO CHECK].
6. **Check the common misses before finalising.** Passport validity for the destination and nationality (rules differ by country; check the official site), visa or permit lead time, the name on the ticket matching the passport exactly, local public holidays that close roads or venues or empty hotels, late check-in cut-off, arrival date a day later after an overnight or long flight, daylight saving changes between booking and travel, and receipts needed for expenses, including for transfers and bags.
7. **Set the approval and booking order.** Confirm the approver has approved the chosen option before any non-refundable booking. Give the booker the exact order to book: long legs first, then hotel and transfers, because a hotel can be cancelled more easily than a fixed ticket. Do not book or pay.
8. **Write the one-page itinerary in local time.** Use confirmation references as placeholders. Include each meeting address and contact role, hotel address and check-in time, transfer plan, and what to do if a connection is missed: who to call first, on which number, and the next fallback. Name the traveller's own contact and the company travel desk or booker.
9. **Prepare the change plan.** State what must be cancelled by when and in what order, what to rebook first if a meeting moves or a leg is disrupted, and which bookings carry a fee. If timings are uncertain, keep the rebook-first list short and explicit.
10. **Self-check.** Every fixed point is met with the agreed buffer; all times carry a zone or local label; costs add up including transfers and bags; every unknown is labelled for lookup rather than stated as fact; and no personal, health, passport or payment detail is recorded.

## Output format

```markdown
**Trip:** [TRAVELLER ROLE] | **Home zone:** [CITY, UTC OFFSET] | **Destination zone:** [CITY, UTC OFFSET]
**Purpose:** [MEETINGS AND DATES] | **Budget:** [AMOUNT, CURRENCY] | **Approver:** [ROLE] | **Booker:** [ROLE]

**Fixed points (local time)**
| Date | Start | End | What | Address | Zone | Can it move? |
|------|-------|-----|------|---------|------|--------------|

**Working backwards**
| Point | Local time | Subtract | Leave or arrive by |
|-------|------------|----------|--------------------|

**Options compared**
| Option | Door-to-door time | Total cost (fare, transfers, bags, nights) | Change and refund rule | Risk | Look up at |
|--------|-------------------|--------------------------------------------|------------------------|------|------------|

**Itinerary (local time)**
| Date | Time | What | Where | Reference |
|------|------|------|-------|-----------|

**Bookings and documents checklist**
| Item | Owner | Status | Due or lead time | Source to verify |
|------|-------|--------|------------------|------------------|

**If something goes wrong**
| Situation | First call | Then |
|-----------|------------|------|

**Change plan:** what to cancel, by when, and what to rebook first.
```

## Example

All times, fares and references below are invented sample inputs for the worked example, not quotes or bookings. The traveller works in a city on UTC+1 and meets in a city on UTC+2 on Wednesday 12 June at 09:30 and 14:00. Agreed buffer: 30 minutes before each meeting and 20 minutes on arrival day. Transfer estimates supplied by the user: hotel to venues 25 minutes, between venues 25 minutes, station to the hotel or venue 2 20 minutes, home to station 30 minutes, airport transfers 30 to 45 minutes.

**Working backwards.** Meeting 1 at 09:30 needs arrival by 09:00. With a 25 minute transfer, leave the hotel at 08:35. Meeting 1 ends 11:00; the 25 minute transfer reaches venue 2 at 11:25, ahead of the 13:30 arrive-by for the 14:00 meeting. Meeting 2 ends 15:30; a 20 minute transfer reaches the station at 15:50 for the 17:10 train. The train takes 2 hours 30 minutes: 17:10 destination time is 16:10 home time, arriving 18:40 home time, then 30 minutes home, so 19:10 home time.

**Options (sample figures).**

| Option | Door-to-door time | Total cost | Change and refund rule | Risk |
|--------|-------------------|------------|------------------------|------|
| A: train both ways, Tuesday out, Wednesday back | Out 4h20 (30 + 60 + 150 + 20 minutes); return 4h40 (20 + 80 + 150 + 30); total 9h00 | Fare 180 + transfers 110 + bags 0 = 290 | [RULE TO CONFIRM] | Low: a later train runs if the meeting overruns [TO CHECK] |
| B: fly both ways | Out 4h30 (45 + 90 + 80 + 25 + 30); return 5h00 (35 + 115 + 80 + 25 + 45); total 9h30 | Fare 140 + transfers 185 + bags 40 = 365 | [RULE TO CONFIRM] | Last flight of the day; a missed flight means an overnight stay |

Both options need the same hotel night, so it is left out of both totals. Option A is 75 less on total cost and 30 minutes shorter door to door. Transfers for A: 25 + 15 + 12 + 18 + 15 + 25 = 110. Transfers for B: 45 + 30 + 12 + 18 + 35 + 45 = 185. All prices, seats and timetables are [TO CONFIRM] in the booking tool and with the carrier.

**Checks.** Both cities are on summer time on these dates, one hour apart; confirm the clock change dates because they differ by country. No local public holiday is shown on the sample calendar for 12 June, but confirm it on the destination's official calendar. Check passport validity and any visa or permit lead time on the destination's official government site for the traveller's nationality. The traveller reaches the hotel at 19:40, or 20:00 with the arrival-day buffer: confirm the latest check-in time in writing. Keep receipts for all transfers and any bag fee for the expense claim.

**Itinerary (local time).** Tuesday 11 June: leave home 14:20; station 14:50; train 15:50 home time; arrive 19:20 destination time; hotel 19:40 (20:00 with buffer). Wednesday 12 June: leave hotel 08:35; venue 1 09:00; meeting 1 09:30 to 11:00; venue 2 11:25; meeting 2 14:00 to 15:30; station 15:50; train 17:10 destination time; home 19:10 home time. References: [TRAIN REF], [HOTEL REF], [MEETING CONTACT ROLE].

**If a connection is missed.** Call the booker or travel desk first, then the carrier, then the hotel to hold the room. On the return, the later train is the fallback [TO CHECK]. **Change plan:** if meeting 2 overruns, cancel the 17:10 seat or move it before the departure cut-off [TO CONFIRM]; rebook the train first, then the home transfer. If the trip moves a day, rebook the hotel and trains together, then transfer times.

## Limits and safety

- Not visa, immigration, health or safety advice. Rules on passports, visas, permits, customs and entry differ by nationality and destination and change often; the traveller checks official government guidance and the company travel team.
- Never invent prices, timetables, flight numbers, seat availability, refund rules, visa rules, public holidays or confirmation numbers. Any figure supplied is a sample or placeholder until confirmed in the booking tool or with the carrier.
- The assistant cannot see live availability or book, pay or cancel anything. The named approver approves, and the booker or traveller books.
- Keep personal and confidential data out of the plan: no passport numbers, dates of birth, payment cards, loyalty numbers, home addresses or health details. Record only the agreed practical arrangement for an access need and never the reason.
- Check every sum and every time zone yourself before acting on the plan. Time zone rules, daylight saving dates and public holidays differ by country.
