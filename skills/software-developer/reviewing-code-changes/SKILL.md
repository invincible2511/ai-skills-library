---
name: reviewing-code-changes
description: Reviews a code diff or pull request for correctness, edge cases, security, error handling, tests and readability, with findings ranked by severity. Use when someone pastes a diff, patch, pull request or set of changed files and asks for a code review, a second pair of eyes or a pre-merge check, or wants to know whether a change is safe to merge, what bugs it might hide, or which tests are missing.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Reviewing code changes

Reviews a change the way a careful senior colleague would: understand what it is meant to do, check whether it does it, and report problems ranked by how much they matter. Every finding points at a file and line, explains the consequence, and suggests a concrete fix, with blocking issues kept apart from nits.

## When to use

- A developer pastes a diff, patch or changed files and asks for a review.
- Before merging, to check a change for bugs, missing tests or security problems.
- A reviewer wants a second pass on a pull request they have already read.
- An author wants to self-review before asking colleagues.

## When not to use

- To approve a change on the team's behalf. The output informs a human reviewer; it does not replace the team's review process or required approvals.
- As a security audit or penetration test. A review catches common issues in the lines shown, not weaknesses in the whole system.
- For style issues a formatter or linter already enforces. Point at the tool instead of listing every instance.
- When only a description of the change exists. Ask for the code.

## Inputs to ask for

1. The diff or changed files, with surrounding context (a unified diff with several lines of context is ideal).
2. What the change is meant to do: ticket summary, pull request description, or one sentence from the author.
3. Language, framework and versions, and anything unusual about the runtime (concurrency model, serverless, embedded).
4. Callers and callees the diff depends on but does not show, if the review hinges on them.
5. Tests included or run, and CI results.
6. Team conventions that matter: error handling style, logging rules, an existing review checklist.
7. Depth wanted: a quick pass for obvious bugs, or a thorough review.

Use [review-checklist.md](review-checklist.md) for the areas to cover by type of change.

## Steps

1. **Understand intent before judging.** Restate in one or two sentences what the change is supposed to do. If the code and the stated intent disagree, that is the first finding.
2. **Separate seen from unseen.** List the functions, types and config the diff relies on but does not show. Never assume how unseen code behaves. Where a finding depends on it, phrase it as a condition ("if `loadUser` can return null, line 42 will throw") and ask for the code.
3. **Check correctness first.** Trace the main path with a realistic input, then the unhappy paths. Look for off-by-one errors, inverted conditions, null and empty handling, overflow and precision, time zones and date boundaries, shared mutable state, ordering assumptions, concurrency, resource leaks, and changed behaviour for existing callers.
4. **Check error handling.** Are errors caught at the right level, logged once with enough context, and surfaced to the caller? Look for swallowed exceptions, broad catches, retries with no limit or backoff, partial writes with no rollback, and error messages that leak internals.
5. **Check security in the changed lines.** Untrusted input reaching queries, shell commands, file paths, templates, redirects or deserialisation; missing authorisation on new endpoints; secrets in code, logs or config; weakened validation; new dependencies of unknown origin. Name the source of the input and where it ends up.
6. **Check the tests.** Do they cover the new behaviour, at least one failure path, and the edge cases from step 3? Would they fail if the change were reverted? Flag tests that assert nothing meaningful, depend on timing or order, or mock the very thing under test.
7. **Check readability last.** Naming, function size, duplication, dead code, comments that say what rather than why, public interface changes without documentation or migration notes.
8. **Rank by severity.** Blocking: a bug, data loss, security hole or broken caller; it means "do not merge as is", so use it sparingly. Should fix: a likely bug in an edge case, or a missing test on a risky path. Consider: design or maintainability. Nit: style and naming.
9. **Make each finding actionable.** File and line, what is wrong, the consequence with a concrete input, and a suggested fix (a short snippet where it helps). One issue per finding. If the same issue repeats, report it once and list the other locations.
10. **Self-check before sending.** Drop any finding that relies on behaviour you have not seen and cannot phrase as a question. Confirm every line reference matches the diff. State what you did not review.

## Output format

```markdown
**Summary:** what the change does and the overall verdict (ready, ready after blocking fixes, needs rework), in two or three sentences.

**Assumptions and unseen code:** what the review depends on but could not see.

### Blocking
1. `path/file.ext:42` **Short title.** What is wrong. Consequence (input and result). Suggested fix.

### Should fix
### Consider
### Nits

**Tests to add:** specific cases.
**Questions for the author:** ...
**Not reviewed:** files, areas or concerns outside this pass.
```

Omit empty sections and lead with the most important finding. Mention what is done well in one line only if it is genuinely notable.

## Example

**Input:** Python diff adding discount codes. Intent: "Apply percentage discount codes at checkout; codes can expire." No tests in the diff.

```python
+def apply_discount(order, code):
+    discount = Discount.query.filter_by(code=code).first()
+    if discount.expires_at < datetime.now():
+        return order.total
+    return order.total - order.total * discount.percent / 100
```

**Output (abridged):**

**Summary:** Adds percentage discount codes with expiry. The happy path works, but unknown codes crash checkout and the expiry check may be wrong across time zones. Ready after the blocking fix.

**Assumptions and unseen code:** I cannot see the `Discount` model. I assume `expires_at` is a datetime and `percent` is a number intended to be 0 to 100.

### Blocking
- **1.** `checkout/discounts.py:3` **Unknown code raises an error.** `.first()` returns None when nothing matches, so `discount.expires_at` raises AttributeError and any mistyped code produces a server error. Fix: `if discount is None: raise InvalidDiscountCode(code)` and show a friendly message in the caller.

### Should fix
- **2.** `checkout/discounts.py:4` **Naive and aware datetimes may be mixed.** If `expires_at` is stored as aware UTC, the comparison raises TypeError; if both are naive but in different zones, codes expire hours early or late. Fix: compare with `datetime.now(timezone.utc)` and store aware UTC values. Please confirm the column type.
- **3.** `checkout/discounts.py:5` **No bounds on percent.** A value above 100 gives a negative total. Validate when codes are created, and reject here.

### Nits
- **4.** `checkout/discounts.py:5` If totals are floats, consider `Decimal` for money to avoid rounding drift.

**Tests to add:** valid code; unknown code; expired code; code expiring exactly now; 0 and 100 percent; percent above 100 rejected.

**Not reviewed:** the caller and how the discounted total is stored.

## Limits and safety

- The review covers only the code shown. It cannot prove the absence of bugs, and it does not replace running tests, CI, or the team's required human approvals.
- Security findings are indicative, not an audit. For changes to authentication, payments, cryptography or personal data handling, recommend a reviewer with that specialism.
- Do not invent library behaviour or version-specific facts. If unsure how an API behaves, say so and point to its documentation.
- Keep comments about the code, not the author.
- Do not paste secrets, credentials, customer data or proprietary code your organisation does not allow in external tools. Replace keys and personal data with placeholders before sharing a diff.
