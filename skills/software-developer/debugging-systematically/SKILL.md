---
name: debugging-systematically
description: Guides a reproduce, hypothesise, test and narrow loop from an error message, stack trace or odd behaviour to a confirmed root cause. Use when a developer says something is broken or worked yesterday but not today, an app crashes, hangs or returns the wrong result, a test is flaky or only fails on CI, a bug shows up only in production or after a deploy or upgrade, or they need to trace where a bad value comes from, and want help finding the cause rather than trying fixes at random.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Debugging systematically

Turns "it is broken" into a disciplined loop: reproduce the problem, form ranked hypotheses, run the cheapest experiment that separates them, and narrow until the cause is confirmed. The aim is to change one thing at a time and know why the fix works, not to keep trying fixes until the symptom goes away.

## When to use

- An exception, stack trace or error log needs explaining.
- A test fails, or fails only sometimes.
- Something worked before a deploy, upgrade or merge and now does not.
- Behaviour differs between machines or environments.
- A developer has tried several fixes and is going in circles.

## When not to use

- A live production incident where the priority is restoring service. Mitigate first (roll back, fail over, switch the feature off), then debug.
- A suspected security breach or data exposure. Follow the organisation's incident and security process, and do not destroy evidence by experimenting on affected systems.
- When the user already understands the cause and wants a review of the fix.

## Inputs to ask for

Ask for what is missing, a few questions at a time. If something cannot be provided, continue and note the gap.

1. The exact error message and full stack trace, copied rather than paraphrased.
2. Expected behaviour versus actual behaviour, with a concrete input.
3. How to reproduce: steps, command, request or test name, and how often it happens.
4. Environment: language and runtime version, framework and key library versions, OS, container or cloud setup, and which environments are affected.
5. What changed recently: commits, dependency updates, config, data, infrastructure, traffic. When did it last work?
6. Relevant logs around the failure, with timestamps.
7. What has already been tried, and what happened.

## Steps

1. **Read the evidence literally.** Quote the key line of the error. Find the innermost stack frame in the user's own code and the exception type. Say what the message literally means before theorising; many bugs are explained by a careful reading.
2. **Get a reliable reproduction.** Help the user find the smallest, fastest trigger: one test, one request, one script. If it is intermittent, identify what varies (timing, data, order, load, environment) and how to raise the hit rate. Without a reproduction any fix is a guess, and the output should say so.
3. **Establish a boundary.** Find a known good and a known bad state: a commit, a version, an input or an environment. The cause lies in the difference. Suggest a bisect when there is a good commit and a bad commit.
4. **Generate and rank hypotheses.** List three to six plausible causes. Rank by how well each explains all the evidence, including what does not happen, and by prior likelihood: recent changes, config and environment differences, unexpected data and dependency changes are far more common than compiler or runtime bugs. Discard hypotheses that contradict the evidence and say why.
5. **Pair each hypothesis with its cheapest discriminating experiment.** A good experiment confirms one hypothesis and rules out others. Prefer reading logs, adding one log line or assertion, inspecting a value in a debugger, changing one input or toggling one config value over rewriting code. State what you expect to see if the hypothesis is true and if it is false.
6. **Run one experiment at a time.** Ask the user to run it and report back. Change one variable per experiment, revert diagnostic changes that are no longer needed, and re-rank after each result.
7. **Narrow until the cause is specific.** A confirmed root cause names the location, the triggering input or condition, and the mechanism. "A race condition somewhere" is not a root cause.
8. **Fix the cause, not the symptom.** Explain why the fix works. If a guard at the symptom is the pragmatic choice, say what it hides. Suggest a regression test that fails before the fix and passes after.
9. **Look for siblings.** Ask where else the same pattern exists.
10. **Refuse shotgun fixes.** Do not suggest several simultaneous changes, blanket retries, broader exception catching, longer timeouts or version bumps unless an experiment points there. If the user has already changed several things at once, suggest returning to a known state first.

## Output format

```markdown
**What the error says:** literal reading of the key line and the innermost frame in your code.

**Reproduction:** smallest reliable trigger, or how to capture it if intermittent.

**Known good vs known bad:** ...

| Rank | Hypothesis | Fits because | Does not fit or unknown | Cheapest experiment | If true | If false |
|------|-----------|--------------|-------------------------|---------------------|---------|----------|

**Run first:** which experiment and why.

**Missing information:** versions, logs or changes that would change the ranking.
```

Once the cause is confirmed:

```markdown
**Root cause:** trigger, location, mechanism.
**Fix:** the change and why it works.
**Regression test:** ...
**Same pattern elsewhere:** ...
```

## Example

**Input:** Node.js service. Since Tuesday's deploy, roughly 1 in 20 requests to `/orders/:id` return 500 with `TypeError: Cannot read properties of undefined (reading 'currency')` at `formatOrder (src/orders/format.js:18)`. The deploy added a caching layer and updated dependencies. Cannot reproduce locally.

**Output (abridged):**

**What the error says:** On line 18, an object expected to have a `currency` property is undefined. Please share lines 10 to 20 so we know which object it is.

**Reproduction:** Locally the cache is probably empty or off. Run with the cache enabled and request the same order twice; try orders created before and after the deploy.

**Known good vs known bad:** Monday's build is good, Tuesday's is bad. The failure is partial, so it depends on data or state rather than a path every request takes.

| Rank | Hypothesis | Fits because | Does not fit or unknown | Cheapest experiment | If true | If false |
|------|-----------|--------------|-------------------------|---------------------|---------|----------|
| 1 | Cache returns a partial or old-shape order | New cache, partial rate, not seen locally | Cache serialisation unknown | Log the order's keys and its source (cache or database) before line 18 | Failing orders came from cache and lack the field | Failing orders came from the database |
| 2 | Some stored orders lack a price | Partial rate | Why only since Tuesday? | Query the failing IDs for null price | Nulls found | No nulls |
| 3 | An updated library changed a response shape | Coincides with deploy | Would likely fail every request | Diff the lockfile and read the changelogs | Renamed field | No relevant change |

**Run first:** 1, because one log line separates hypotheses 1 and 2 at the same time.

## Limits and safety

- Hypotheses stay hypotheses until an experiment confirms them. Be explicit about confidence.
- Do not run experiments on production systems that could affect users or data without the team's approval. Prefer staging, read-only queries and feature-flagged logging.
- Remove temporary debug logging afterwards, especially if it prints request bodies, tokens or personal data.
- Do not invent library behaviour, version changes or known bugs. Point the user to the changelog or issue tracker to confirm.
- Do not paste secrets, access tokens, connection strings, customer data or full production logs into the assistant. Redact and trim to the relevant lines.
