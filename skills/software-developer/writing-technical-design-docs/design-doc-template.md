# Design doc template

Copy this structure and fill in each section, deleting the guidance lines as you go. If a section does not apply, keep the heading and write "Not affected" with one reason.

```markdown
# [Feature name]: design

**Status:** draft  **Author(s):**  **Reviewers:**  **Last updated:**

## Summary
One paragraph: the problem, the chosen approach, the main trade-off.

## Context
- What happens today, with a concrete example.
- Who is affected and how often.
- Why now: cost of not acting, deadlines, dependencies.
- Related product briefs or designs.

## Goals
- Outcomes written so you can check they were met.

## Non-goals
- Adjacent work this design deliberately does not do.

## Options considered
### Option A: do nothing or the minimal change
### Option B
### Option C

| Option | Meets goals | Build cost | Operating cost | Risks | Makes harder later |
|--------|-------------|------------|----------------|-------|--------------------|

**Decision:** the chosen option, the deciding trade-off, and what would change the decision.

## Proposed design
- Components and their responsibilities.
- The main flow, step by step.
- Failure modes: each dependency slow, down or returning bad data.

## Data changes
- New or changed tables, fields, indexes, events.
- Migration and backfill; behaviour for existing records.
- Retention and deletion.

## API changes
- Endpoints or interfaces: request, response, errors.
- Backward compatibility and versioning.
- Consumers that must change, and in what order.

## Cross-cutting concerns
- Security and privacy: what data, who can access it, authorisation checks.
- Observability: logs, metrics, alerts and dashboards that show it works.
- Performance and cost: expected load, with assumptions marked.
- Accessibility and localisation for user-facing parts.

## Rollout and rollback
| Step | What ships | Flag | Success signal | Rollback |
|------|-----------|------|----------------|----------|

Steps that cannot be rolled back:

## Testing
- Unit, integration, end-to-end and load tests needed, and the test data they need.

## Risks
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|

## Open questions
| Question | Who can answer | What it blocks | Needed by |
|----------|---------------|----------------|-----------|
```

## Review prompts

Questions reviewers often ask. Answer them in the doc before they come up.

- What happens to existing data and existing clients on day one?
- What is the smallest version of this that would still meet the goals?
- How will we know it is working in production, and how will we know it is not?
- What is the worst case if the riskiest assumption is wrong?
