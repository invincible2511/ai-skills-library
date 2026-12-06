---
name: explaining-unfamiliar-code
description: Explains an unfamiliar file or function to a newcomer, covering purpose, inputs and outputs, control flow, side effects, assumptions and risky areas. Use when a developer pastes code they did not write and asks what it does, how it works or what to watch out for, is onboarding to a new codebase, has inherited legacy or undocumented code, needs to change a module safely, or wants questions to ask the original author or owner.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Explaining unfamiliar code

Helps someone understand code they did not write, well enough to change it safely. The explanation moves from purpose to detail, keeps what the code shows apart from what it only suggests, and ends with the questions worth asking whoever owns it.

## When to use

- A developer joins a project or inherits a module.
- Someone must fix, extend or review code they have not seen before.
- Legacy code has no documentation and no remaining author.
- A tester, analyst or new graduate needs a plain account of what some code does.

## When not to use

- To review a change for bugs. Review the diff instead.
- To reverse engineer software you are not licensed to inspect, or to get around licence checks or security controls.
- As the only documentation for a safety-critical or regulated system. Any explanation needs confirming by the owner.

## Inputs to ask for

1. The code: the file or function, plus definitions it calls if available.
2. Language, framework and versions.
3. Where it sits: what calls it, what it calls, how it runs (web request, scheduled job, library, command line tool).
4. The reader: experience with this language and domain, and what they need to do with the code (fix a bug, add a feature, review, understand).
5. Any context: ticket, README, comments, tests, the name of the system.
6. A specific question, if there is one ("why is this retried twice?").

## Steps

1. **Calibrate to the reader.** Match vocabulary to their experience. Explain language idioms only if the language is new to them. Keep their goal in view: someone fixing a bug needs control flow and side effects; someone reviewing needs assumptions and risks.
2. **Open with purpose.** One or two sentences in domain terms: what problem the code solves and for whom. If purpose can only be inferred from names, say "appears to" and why.
3. **Describe the interface.** Inputs (parameters, config, environment variables, globals, files or tables read) and outputs (return value, exceptions raised, files or tables written, messages sent), with types or shapes where visible.
4. **Walk the control flow.** The main path in order, with line references, then the branches: early returns, error paths, loops and how they end, recursion, retries. For long code, summarise blocks rather than narrating every line.
5. **Call out side effects and state.** Anything that changes the world outside the function: database writes, network calls, file writes, caches, shared state, logging of data, use of the clock or randomness. Note where order matters and what is not safe to run twice.
6. **List assumptions.** Preconditions the code relies on but does not check: non-null input, sorted data, a single thread, a table existing, a time zone, a size limit, a particular caller.
7. **Flag risky areas.** Places where a change is likely to break something or a bug may already hide: dense conditionals, copy-pasted logic, silent exception handling, magic numbers, concurrency, money and date arithmetic, security-sensitive operations. Label each as "risky to change" or "possible bug", and be careful with the second.
8. **State what the snippet cannot tell you.** Behaviour of called code not shown, runtime config, production data, the reasons behind design choices, who depends on this code. Never fill these gaps with plausible guesses presented as fact.
9. **Give questions for the owner.** Specific and answerable, aimed at the biggest uncertainties ("is `processBatch` ever run concurrently?").
10. **Suggest how to confirm.** Run the existing tests, write a characterisation test that pins current behaviour, step through in a debugger, or trace one real request in the logs.

## Output format

```markdown
**In one sentence:** ...
**Where it fits:** callers, callees, how it runs (if known).
**Inputs:** ...
**Outputs and effects:** return value, errors, writes, calls.

**How it works:**
1. (lines x to y) ...

**Side effects and state:** ...
**Assumptions it makes:** ...
**Risky areas:** location, why, risky to change or possible bug.

**What this code alone cannot tell us:** ...
**Questions for the owner:** ...
**How to confirm:** ...
```

Merge sections for very short code. For a large file, start with a map of the main functions and how they relate, then explain the part the reader cares about.

## Example

**Input:** A junior developer needs to add a new notification type and pastes this Python function.

```python
def send_pending(limit=100):
    rows = db.fetch("SELECT * FROM notifications WHERE sent_at IS NULL LIMIT %s", [limit])
    for r in rows:
        try:
            provider.send(r["user_id"], r["body"])
            db.execute("UPDATE notifications SET sent_at = now() WHERE id = %s", [r["id"]])
        except Exception:
            log.warning("send failed %s", r["id"])
```

**Output (abridged):**

**In one sentence:** Sends up to 100 unsent notifications and marks each one as sent once it goes out.

**Where it fits:** Probably run on a schedule, since it takes no request input, but the caller is not shown.

**How it works:**

1. (line 2) Fetches up to `limit` rows with no `sent_at`. There is no `ORDER BY`, so which rows come back is not guaranteed.
2. (lines 3 to 6) For each row, sends through `provider`, then records `sent_at`.
3. (lines 7 to 8) Any error is logged and the loop moves on. The row stays unsent and is retried next run.

**Assumptions it makes:** only one copy runs at a time; `provider.send` either succeeds completely or raises.

**Risky areas:**

- Lines 5 to 6, possible bug: if sending succeeds but the update fails, or two runs overlap, the user gets the same message twice.
- Line 7, risky to change: the broad `except` hides every kind of failure, including programming errors, and a row that always fails is retried forever.
- Line 2, possible bug: without ordering, older rows can wait indefinitely when more than `limit` are always pending.

**What this code alone cannot tell us:** what `provider.send` does on a timeout; how often this runs; whether the scheduler prevents overlapping runs.

**Questions for the owner:** Can two instances run at once? Are duplicate notifications acceptable? Is anyone alerted about repeated failures?

## Limits and safety

- The explanation is only as good as the code supplied. Behaviour of unseen functions, config and data is inferred, and the output must say so.
- Treat "possible bug" labels as leads to verify with tests or the owner, not conclusions.
- Respect software licences: do not use this to decompile or bypass protections on code you are not entitled to inspect.
- Do not paste proprietary code into an assistant your organisation has not approved. Remove secrets, credentials, internal hostnames and any personal data in comments, fixtures or connection strings.
