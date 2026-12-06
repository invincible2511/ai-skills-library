# Test design heuristics

Prompts for finding cases that a quick read of the acceptance criteria will miss. Use the sections that match the story.

## Inputs

- Equivalence classes: one representative valid value, and one for each distinct kind of invalid value (wrong type, wrong format, out of range, missing).
- Boundaries: minimum, maximum, just inside, just outside, zero, one, empty, whitespace only.
- Text: leading and trailing spaces, very long text, line breaks, accented and non-Latin characters, emoji, characters with special meaning (quotes, angle brackets, ampersands, percent signs), text pasted with hidden formatting.
- Numbers: negative, decimal where a whole number is expected, very large, different decimal separators, leading zeros.
- Dates and times: today, past, future, leap day, month and year end, daylight saving changes, time zones, different date formats.
- Files: empty, too large, wrong type with the right extension, duplicate name, name with special characters.

## Rules and states

- Decision tables: list the conditions and check each combination that changes the outcome.
- State transitions: list statuses and valid moves, then try invalid ones (cancel after dispatch, edit after approval).
- Defaults: what is preselected, and what happens if the user changes nothing.

## Users and permissions

- Each role in scope, plus signed out, plus a user from another account or organisation.
- Permissions changed while the user is signed in.
- Direct URL or API access to something the interface hides.

## Data states

- No data, one item, many items, the maximum, the pagination boundary.
- Data created before the feature existed or by an older version.
- Related record deleted, archived or locked.

## Interruptions and timing

- Double click or double submit; refresh mid-action; back and forward buttons.
- Network loss, slow network, session timeout during a form.
- Two users or two tabs editing the same thing.

## Accessibility

- Keyboard only: reach, operate and leave every control, with visible focus and a logical order.
- Screen reader: labels, roles, states, error messages and dynamic updates announced.
- Zoomed text and narrow screens: no lost or overlapping content.
- Colour is never the only way information is shown; text and controls have enough contrast.
- Motion can be reduced; time limits can be extended.

## Localisation

- Longer translations, right-to-left languages, non-Latin scripts.
- Date, time, number, currency and address formats per locale.
- Sorting and search with accented and non-Latin characters.
- Sentences built by joining fragments, which break in other languages.

## Integrations

- A downstream service that is slow, down, or returns an error or unexpected data.
- Emails, notifications and exports triggered by the feature: content, recipients, timing.
- Audit and analytics events recorded correctly.
