# Code review checklist

Areas to check, grouped by the kind of change. Use the first section on every review, then only the sections that match the diff.

## Every change

- Does the code do what the description says, and nothing unexplained besides?
- What happens with empty, null, zero, negative, very large, duplicate and malformed input?
- Are existing callers affected by changed signatures, defaults, return values or exceptions?
- Are errors handled, logged once with context, and reported to the caller?
- Is there a test that would fail without this change?

## Data and persistence

- Migrations: reversible, safe on a large table while the application is running, sensible values for existing rows.
- Transactions cover all writes that must succeed or fail together.
- Queries inside loops, missing indexes for new filters, unbounded result sets without pagination.
- Data written in one form and read in another: time zones, encodings, units, money stored as floats.

## APIs and interfaces

- Backward compatibility for existing clients: removed or renamed fields, changed types, new required parameters.
- Input validation at the boundary, with clear error responses.
- Authorisation on every new endpoint or action, not only authentication.
- Idempotency for operations clients may retry.

## Concurrency and async

- Shared mutable state, check-then-act races, missing locks or atomic operations.
- Async calls that are never awaited; background tasks that swallow errors.
- Timeouts, cancellation and clean-up on every external call.

## Security

- Untrusted input reaching SQL, shell commands, file paths, HTML templates, redirect targets, server-side requests or deserialisation.
- Secrets in code, committed config, logs or error messages.
- Personal data logged or returned more widely than needed.
- New dependencies: maintained, licence acceptable, versions pinned.

## Frontend

- Loading, empty and error states.
- Keyboard access, visible focus, labels and contrast for new controls.
- Text that will be translated: no sentences built by joining fragments, room for longer words.
- User-supplied content rendered without escaping.

## Tests

- Assertions check behaviour, not implementation details.
- No uncontrolled reliance on the clock, random order or the network.
- Test names describe the scenario and the expected result.

## Operations

- Logs and metrics for the new path, at a sensible level.
- A feature flag or rollback path for risky changes.
- Config changes documented and present in every environment.
