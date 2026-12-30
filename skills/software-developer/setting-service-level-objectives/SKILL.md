---
name: setting-service-level-objectives
description: Defines service level objectives for a software service, with indicators users notice, a target, a time window, an error budget and a policy for spending it. Use when a team asks how reliable a service should be, wants SLOs, SLIs, uptime or latency targets, needs an error budget, gets too many alerts to know what matters, or must decide between new features and reliability work.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Setting service level objectives

Turns a vague reliability wish into two or three measurable objectives tied to the journeys users care about, with an error budget and an agreed policy for when it runs out. The assistant keeps the arithmetic exact, separates internal objectives from contractual promises, and leaves legal or commercial questions to their owners.

## When to use

- A team asks how reliable a service should be, or wants uptime, latency or freshness targets.
- Reliability arguments keep repeating and no one agrees what "good enough" means.
- Alert noise is high and the team needs to know which failures deserve a page.
- The team must choose between shipping features and fixing reliability, and wants a shared rule rather than a weekly argument.
- An existing set of objectives needs review, tightening or loosening after a quarter.

## When not to use

- Adding metrics, logs or traces to code. That is a separate engineering task.
- Writing an incident review after a failure; use its findings as input here once it exists.
- Signing, changing or interpreting a contract or service level agreement. Pass those questions to the legal or commercial owner.
- Setting availability promises for a third party supplier. Use their published terms and your own risk process.

## Inputs to ask for

Before anything else, remind the user: do not paste personal or confidential data, customer records, secrets, access tokens or contract text you are not allowed to share. Use aggregate counts, placeholders such as `[SERVICE]` and `[JOURNEY]`, and rough volumes where exact figures are confidential.

1. Service and its most important user journeys, such as sign in, pay, search or view an order. Ask which failures lose money, block access or damage trust.
2. How traffic reaches the service and where it can be measured: load balancer, gateway, client telemetry, synthetic checks or batch logs.
3. Request volumes and observed success and latency for the last 8 to 12 weeks, if available. Say if none exist.
4. Known pain points, recent incidents and user complaints, so objectives cover what people notice.
5. Dependencies and their known reliability or objectives, since a service cannot usually be more reliable than what it waits on.
6. Traffic pattern and release cadence: quiet and peak periods, batch windows, how often risky changes ship.
7. Any external service level agreement, for context only. Note that legal or commercial owns it.
8. Who owns the service, who agrees the error budget policy, and who is informed.

## Steps

1. **Start from journeys, not existing metrics.** List the two or three journeys where failure matters most. Pick at most two or three objectives for the service and say plainly which journey each covers. If given twenty candidate metrics, keep the ones a user would notice and park the rest as internal diagnostics. A dashboard full of green infrastructure metrics while checkout fails is the common trap.

2. **Define valid events and good events.** An indicator is good events divided by valid events, measured as close to the user as possible: at the edge, gateway, synthetic probe or client, not on a host's CPU or memory. Write down what is excluded from valid, such as health checks, internal probes, load tests and scanner traffic. Decide 4xx on purpose: customer-caused validation errors are usually excluded from valid because they are a working service answering a bad request; 5xx failures count as bad, and so do 429 rate limits unless the caller broke an agreed limit. A wrong password is not a failure, but a sudden jump in rejected sign-ins can be, so watch the share. Record the rule once and apply it everywhere.

3. **Choose the indicator type.** Availability is the share of valid requests that succeed, using status codes. Latency is the share of valid requests answered under a threshold, never the average, because an average hides the slow tail users feel. Freshness is the share of time the newest record in a pipeline is under a stated age. Correctness is the share of records that match the source or pass a stated check. For pipelines and batch jobs, measure at the output users read, and say which runs count as valid.

4. **Set the target from history and need, never at 100 per cent.** Look at the last 8 to 12 weeks, what users accept, and what dependencies can actually deliver. A target above a dependency's own reliability usually fails. 100 per cent is the wrong target: it cannot be reached in practice, leaves no room for change and pushes people to hide errors. Tighter targets cost more in engineering, redundancy and slower releases; say so. Keep an internal objective stricter than any promised service level agreement, and send agreement questions to the legal or commercial owner. With no history, set a provisional target, measure for a month, then confirm it.

5. **Pick the window.** Use a rolling 28 or 30 day window for most services. It is long enough to smooth weekly traffic and batch cycles, short enough to reflect how the service behaves now, and rolling so old incidents fall out gradually instead of budgets resetting on the first of the month. Use a longer window only for rare, low-traffic or seasonal journeys, and explain why. Align to calendar months only if reporting demands it, and note the reset cliff.

6. **Do the error budget arithmetic exactly.** A 30 day window is 43,200 minutes. Time based budget = (1 minus target) times 43,200 minutes: 99.9 per cent gives 43.2 minutes of full outage, 99.95 per cent gives 21.6 minutes, and 99.5 per cent gives 216 minutes (3 h 36 min). Request based budget = (1 minus target) times valid requests: 2,000,000 valid requests at 99.9 per cent allows 2,000 bad requests. For latency, apply the budget to the valid events of that latency indicator, meaning the requests eligible for that measurement. Recheck every figure and state the window and basis next to it.

7. **Set burn rate alerts.** Burn rate is the error rate divided by the error budget fraction; a burn rate of 1 uses the whole budget exactly over the window. For a 30 day window, 14.4 over 1 hour uses 2 per cent of the budget, 6 over 6 hours uses 5 per cent, and 1 over 3 days uses 10 per cent. Pair every long window with a short one, such as 5 minutes beside 1 hour, so the alert clears soon after the problem stops. Page for fast burn, ticket for slow burn. Do not page on a single failed request or a raw error count; alert on budget consumption. Services with little traffic need another way: one failure can burn a large share of the budget, so use longer windows, combine related journeys or services, or run synthetic test requests, and set thresholds against the count the service actually receives.

8. **Agree the error budget policy before it is needed.** Name the roles who decide, not a person's name alone. State what stops when the budget is spent: risky feature releases and changes to the service, with a threshold where warnings start. State what continues: security fixes, reliability work, rollbacks, urgent fixes and work needed to complete a safe rollback. Say how a freeze ends, for example the budget recovers to a stated level and a short review is signed off. State who can grant exceptions and how they are recorded. Get product and engineering to agree it in advance, and make clear it is a shared rule, not a punishment.

9. **Review after a quarter.** Compare target and result for each objective. If the target is met and users still complain, the indicator is wrong or measures the wrong place; change the indicator or journey, not only the number. If the budget is never touched, the target is too loose or the team is being too cautious; consider tightening it or releasing faster. Check that exclusions still make sense and that traffic and seasonality have not shifted the picture.

10. **Produce the document and, only if asked, an illustrative query.** Fill the Markdown table and policy. If the user asks for Prometheus style ratio queries, write one per indicator and label it clearly as a starting point to adapt: metric names, labels, route names and histogram buckets must be checked against the real system. Never present an untested query as working.

11. **Self-check.** Confirm there are two or three objectives covering real journeys, each indicator names valid, good, threshold and measurement point, no target is 100 per cent, windows are stated, numbers are recalculated, alerts pair long and short windows, low traffic is addressed, the policy names roles and the freeze end, and no service level agreement, statistic or guarantee was invented.

## Output format

```markdown
**Service:** [SERVICE] | **Owner:** [ROLE] | **Window:** [28 or 30 day rolling] | **Last reviewed:** [DATE]

**Objectives**
| Objective | Journey | Indicator (good and valid events) | Target | Window | Budget | Alerts | Owner |
|-----------|---------|----------------------------------|--------|--------|--------|--------|-------|

**Error budget policy**
| State | Who decides | What stops | What continues | How it ends | Exceptions |
|-------|-------------|------------|----------------|-------------|------------|

**Review plan:** quarterly date, what to compare, signs the indicator is wrong or the target too loose.

**Optional Prometheus style query (adapt to real metric names):** [one ratio query per indicator]
```

## Example

**Input (abridged):** Checkout API for an online shop. Journeys: submit a payment and view the order confirmation. Last 8 weeks show about 2,000,000 valid payment requests per 30 days after excluding health checks and customer-caused 4xx validation errors. Weekday lunchtime and Sunday evening are peaks. No external service level agreement. Releases several times a week. Proposed targets: 99.9 per cent availability and 99 per cent of successful payments answered under 800 ms. Service owner, engineering manager and product manager agree the policy; customer support is informed.

**Output (abridged):** Window 1 to 30 April, 30 days (43,200 minutes).

| Objective | Indicator | Target | Budget for the window | Observed April | Budget used |
|-----------|-----------|--------|-----------------------|----------------|-------------|
| Payment submission availability | Successful 2xx responses divided by valid payment requests; valid excludes health checks and customer-caused 4xx | 99.9 per cent | 2,000 bad requests | 1,000 bad requests | 50 per cent |
| Payment submission latency | Successful payment requests answered under 800 ms divided by successful payment requests | 99 per cent | 19,990 slow requests | 9,995 slow requests | 50 per cent |

Order confirmation has no objective yet, because no measurements were supplied: measure it for a month, then set one.

The availability budget follows from 2,000,000 times 0.001 = 2,000; the observed 1,000 failures are 0.05 per cent of valid requests, which is 50 per cent of the budget, leaving 1,000. Successful requests are 2,000,000 minus 1,000 = 1,999,000, so the latency budget is 1 per cent of 1,999,000 = 19,990 slow requests; the observed 9,995 are 0.5 per cent of successful requests, which is 50 per cent of that budget, leaving 9,995. The availability target in time equals 43.2 minutes of full outage over 30 days.

On 12 April a fault caused 40 failed payments in one hour. One hour holds about 2,000,000 divided by 720 = 2,778 valid requests, so the budget for that hour was 2.78 bad requests; 40 divided by 2.78 = 14.4. The burn rate was 14.4, using 2 per cent of the monthly budget, so the fast burn page fired. The 5 minute window also exceeded 14.4 while the fault continued and cleared within 5 minutes of the fix.

**Policy agreed:** at 50 per cent budget used, review in the next team meeting; at 75 per cent, changes to payment submission need service owner sign-off; at 100 per cent, risky feature releases stop while security fixes, reliability work, rollbacks and urgent fixes continue; the freeze ends when every budget that was spent has at least 25 per cent remaining over the rolling 30 days and the service owner and engineering manager sign a short review. Exceptions need both the engineering manager and the product manager, recorded in the review. Both indicators ended April at 50 per cent, so the 50 per cent review is due at the next team meeting and no pause applied.

## Limits and safety

- The objective is an internal target, not a contract. Service level agreement wording, credits and remedies belong to the legal or commercial owner and vary by company and country; do not interpret or promise them.
- Never invent traffic figures, incident history, dependency reliability, standards or guarantees. Mark missing data as provisional and ask for a month of measurement.
- Keep customer details, secrets, contract text and internal hostnames out of the assistant. Use placeholders and aggregate counts.
- A Prometheus style query is illustrative unless tested against real metric names and labels. Check it before relying on it.
- The service owner, engineering manager and product owner remain responsible for the targets, the budget policy and any decision to pause releases.
