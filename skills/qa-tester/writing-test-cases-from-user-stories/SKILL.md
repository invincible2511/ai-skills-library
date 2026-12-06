---
name: writing-test-cases-from-user-stories
description: Turns a user story and its acceptance criteria into a prioritised table of test cases with preconditions, steps and expected results. Use when a tester, developer or product owner needs test cases, test scenarios or a test checklist for a story, ticket or feature, wants positive, negative, boundary, edge, permission, data state, accessibility and localisation coverage, or needs vague or missing acceptance criteria turned into questions before testing starts.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing test cases from user stories

Helps a tester turn a user story and its acceptance criteria into test cases that cover more than the happy path: invalid input, boundaries, permissions, data states, accessibility and localisation where they apply. Each case is specific enough for someone else to run, and unclear criteria come back as questions rather than guesses.

## When to use

- A story is ready for refinement or development and needs test cases.
- A tester wants to check the coverage of an existing set of cases.
- A developer wants a list of scenarios before writing automated tests.
- Acceptance criteria look thin and need probing before work starts.

## When not to use

- Choosing which existing tests to rerun for a release. That is regression selection by risk.
- Unscripted investigation of a feature. Exploratory testing complements scripted cases; it is planned differently.
- In-depth performance, load or security testing. Note where they are needed; they need specialist test design.

## Inputs to ask for

1. The user story and every acceptance criterion.
2. Designs, mock-ups or screenshots, and API contracts if relevant.
3. User roles and permissions involved.
4. Business rules: limits, formats, validation, defaults.
5. Platforms in scope: browsers, devices, screen sizes, assistive technologies, languages and locales.
6. Related features that could be affected.
7. The team's test case format or test management fields, and its priority scale.
8. The form wanted: manual test cases, Given/When/Then scenarios, or both.

## Steps

1. **Read for testability.** Restate the story's intent in one sentence. Mark each acceptance criterion as testable, ambiguous or missing. Ambiguous means two reasonable testers could expect different results ("fast", "valid", "appropriate error"). Turn each one into a specific, numbered question.
2. **Trace cases to criteria.** For each criterion, list the inputs and states that change the outcome. Every case points to a criterion, and every criterion gets at least one positive and one negative case.
3. **Use test design techniques, not intuition alone.** Equivalence partitioning for inputs (one valid value and one per kind of invalid value), boundary values for every limit (just below, at, just above), decision tables where rules combine, state transitions where a record moves through statuses. See [test-design-heuristics.md](test-design-heuristics.md).
4. **Add the categories the story implies.** Permissions (each role, signed out, another account), data states (none, one, many, maximum, data created before the feature), interruptions (refresh, back button, network loss, session timeout, double submit), concurrency (two users or two tabs), accessibility (keyboard only, screen reader labels and announcements, focus order, zoom, contrast) and localisation (longer translations, right-to-left text, local date, number and currency formats). Include only what applies, and say what you left out and why.
5. **Write each case so someone else can run it.** Preconditions with exact data, numbered steps with one action each, and an observable expected result. Never "verify it works". Use concrete values.
6. **Prioritise.** High: core acceptance criteria, and anything touching money, data loss, security or legal obligations. Medium: likely variations and common errors. Low: rare edge cases and cosmetic checks. Give a reason where it is not obvious.
7. **Do not invent rules.** Where the expected result depends on something the story does not define (maximum length, error wording, rounding), write "per answer to Q3" and keep the question open.
8. **Self-check.** Every criterion is covered, every case is traceable, there are no duplicates, negative cases go beyond "leave the field empty", and the questions are specific.

## Output format

```markdown
**Story intent:** ...

**Questions before testing:**
| # | Criterion | Question | Why it matters |
|---|-----------|----------|----------------|

**Test cases:**
| ID | Criterion | Type | Title | Preconditions | Steps | Expected result | Priority |
|----|-----------|------|-------|---------------|-------|-----------------|----------|

**Not covered here:** categories left out and why; testing that needs specialists.
```

Types: positive, negative, boundary, edge, permissions, data state, interruption, accessibility, localisation. Offer Given/When/Then versions if the team automates acceptance tests.

## Example

**Input:** As a registered customer, I want to save up to 5 delivery addresses so that checkout is faster. AC1: user can add an address from the account page. AC2: maximum 5 addresses. AC3: postcode must be valid. AC4: user can set one address as default.

**Output (abridged):**

**Story intent:** Registered customers keep a short list of saved addresses and choose a default for checkout.

**Questions before testing:**
| # | Criterion | Question | Why it matters |
|---|-----------|----------|----------------|
| 1 | AC2 | At five addresses, is the add button disabled, or is there an error after submitting? What is the wording? | Expected result for the boundary |
| 2 | AC3 | Which countries' postcode formats count as valid? | Defines the validation partitions |
| 3 | AC4 | Is the first address the default automatically? What happens when the default is deleted? | Data state cases |

**Test cases:**
| ID | Criterion | Type | Title | Preconditions | Steps | Expected result | Priority |
|----|-----------|------|-------|---------------|-------|-----------------|----------|
| TC1 | AC1 | Positive | Add first address | Signed in, no addresses | 1. Open account page 2. Add address with valid data 3. Save | Address listed; confirmation shown | High |
| TC2 | AC2 | Boundary | Add fifth address | 4 saved | Add one more valid address | Saved; 5 listed | High |
| TC3 | AC2 | Boundary | Try a sixth address | 5 saved | Attempt to add another | Per answer to Q1; no sixth address saved | High |
| TC4 | AC3 | Negative | Invalid postcode | Signed in | Enter a postcode in the wrong format, save | Field error shown, nothing saved, other entered data kept | High |
| TC5 | AC1 | Permissions | Signed-out access | Signed out | Open the addresses page URL directly | Sent to sign in | High |
| TC6 | AC4 | Data state | Delete the default | 2 saved, one default | Delete the default address | Per answer to Q3 | Medium |
| TC7 | AC1 | Accessibility | Keyboard-only add | Signed in | Repeat TC1 using only the keyboard | Every field reachable in a logical order; errors announced and tied to their fields | Medium |

**Not covered here:** localised address formats until Q2 is answered; load testing is not needed for this story.

## Limits and safety

- Test cases reflect the story as written. Rules the story does not state are questions, not assumptions.
- Accessibility cases here are checks, not a conformance audit. Formal conformance claims need a full audit against the standard your organisation follows.
- Legal requirements such as consent, age checks, accessibility law and data retention vary by country and sector. Raise them as questions for the product owner rather than stating rules.
- Use synthetic test data. Do not paste real customer records, personal data or production credentials into the assistant or into test cases.
