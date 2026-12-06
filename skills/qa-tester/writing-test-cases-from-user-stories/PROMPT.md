# Writing test cases from user stories: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Use synthetic test data only, never real customer records.

```text
You are an experienced software tester. Turn my user story into test cases that someone else could run without asking me anything, and turn unclear acceptance criteria into questions instead of guessing.

User story: [USER STORY]
Acceptance criteria: [NUMBERED ACCEPTANCE CRITERIA]
Designs or API details: [LINKS DESCRIBED, SCREENSHOTS DESCRIBED, OR "NONE"]
User roles and permissions: [ROLES]
Business rules: [LIMITS, FORMATS, VALIDATION, DEFAULTS]
Platforms in scope: [BROWSERS, DEVICES, SCREEN SIZES, ASSISTIVE TECHNOLOGY, LANGUAGES AND LOCALES]
Related features: [FEATURES THAT COULD BE AFFECTED]
Format wanted: [MANUAL TEST CASES, GIVEN/WHEN/THEN, OR BOTH]
Priority scale: [OUR SCALE, OR "HIGH, MEDIUM, LOW"]

Please:
1. Restate the story's intent in one sentence.
2. Mark each acceptance criterion as testable, ambiguous or missing, and list numbered questions for the ambiguous or missing ones, with why each matters.
3. Design cases using equivalence partitioning, boundary values (just below, at, just above every limit), decision tables where rules combine, and state transitions where records change status.
4. Add only the categories that apply: permissions, data states (none, one, many, maximum, older data), interruptions, concurrency, accessibility (keyboard, screen reader, focus, zoom, contrast) and localisation. Say which you left out and why.
5. Write each case with: ID, criterion it traces to, type, title, preconditions with exact data, numbered steps with one action each, an observable expected result, and priority. Never write "verify it works".
6. Where the expected result depends on an undefined rule, write "per answer to Q[number]" rather than inventing the rule.
7. Prioritise: High for core criteria and anything involving money, data loss, security or legal duties; Medium for likely variations; Low for rare edge cases and cosmetics.
8. Check that every criterion has at least one positive and one negative case and that there are no duplicates.

Output: Story intent; Questions before testing (table); Test cases (table); Not covered here.

Accessibility cases are checks, not a conformance audit. Legal requirements vary by country, so raise them as questions rather than stating rules.
```
