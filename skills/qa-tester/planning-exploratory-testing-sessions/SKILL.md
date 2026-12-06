---
name: planning-exploratory-testing-sessions
description: Plans timeboxed exploratory testing sessions with charters, heuristics, test ideas, a notes template and debrief questions. Use when a tester wants to explore a new feature, release, risky change or poorly specified area without scripted cases, needs session charters in the form explore X with Y to discover Z, wants test ideas and heuristics for a product area, or needs to structure a bug bash, session notes or a debrief for a team.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Planning exploratory testing sessions

Helps a tester plan exploratory testing that is focused and accountable without being scripted. The plan breaks an area into short sessions, each with a charter (explore a target, with resources, to discover information), a timebox, heuristics and starting ideas, plus the notes and debrief that turn a session into findings others can use.

## When to use

- A new or changed feature needs testing beyond the scripted cases.
- Requirements are thin and the team needs to learn how the product actually behaves.
- A risky release needs targeted investigation in limited time.
- A bug bash needs structure so people do not all test the same thing.
- A tester wants to report exploratory work in a way managers and developers can follow.

## When not to use

- When each check must leave repeatable evidence, as in some regulated or contractual sign-offs. Use scripted cases there, and explore to find what the scripts miss.
- As a replacement for regression testing of known critical paths.
- On production systems with real customer data, or with actions that have real effects (payments, messages to customers), without explicit approval and safeguards.

## Inputs to ask for

1. The product area or feature, and what changed.
2. Risks and concerns: what the team is worried about, past defects, complaints.
3. Available documentation: stories, designs, API specifications, release notes.
4. Test environment, test accounts and data, and tools (browser developer tools, API client, log access, read-only database access).
5. Time available and number of testers.
6. Who will read the results and what decision they need to make (release decision, refinement, risk review).

## Steps

1. **Model the area.** List its parts and surroundings: user flows, inputs, data, states, integrations, platforms, roles. Mark what changed and what has a history of defects. This map is what charters are cut from.
2. **Rank risks.** For each part, ask what could go wrong that would matter to users or the business. Rank by impact and likelihood, and give most sessions to the top risks.
3. **Write charters.** One per session, in the form "Explore [target] with [resources, techniques or data] to discover [information]". The target must be small enough for one session, and "to discover" names a risk or question, not just "bugs". Write five to ten and rank them.
4. **Set timeboxes.** Sessions of roughly 45 to 120 minutes of uninterrupted work suit most teams: shorter for narrow charters, longer when setup is heavy. Plan a short debrief after each, and keep some time free for charters that emerge from earlier sessions.
5. **Give each charter heuristics and starting ideas.** Pick two to four that fit: boundaries and limits, interruptions (back, refresh, timeout, offline), data variety (empty, huge, special characters, old data), roles and permissions, state changes and undo, concurrency (two tabs, two users), configuration and locale, error recovery, consistency with similar features, following data into downstream systems. Add three to six concrete test ideas.
6. **Define what to record.** Use [session-notes-template.md](session-notes-template.md): setup, what was tried, bugs, issues and questions, coverage, and the time split between testing, bug investigation and setup.
7. **Prepare debrief questions.** What did you test, and what not? What did you find? What surprised you? What blocked you? What should the next session be? How confident are you in this area, and why?
8. **Plan the roll-up.** Decide how results reach the decision-maker: coverage against the risk list, bugs by severity, open questions, and a plain confidence statement per area.
9. **Self-check.** Every charter has a clear "to discover"; the top risks all have sessions; charters do not overlap much; timeboxes fit the time available; environment safety rules are stated.

## Output format

```markdown
**Area model:** parts, what changed, risk ranking (short table)

### Charter 1 ([priority], [timebox])
Explore ... with ... to discover ...
- Heuristics: ...
- Test ideas: ...
- Setup and data: ...
- Out of scope: ...

**Schedule:** who runs which session and when; time kept free for follow-up charters.
**Debrief questions:** ...
**Reporting:** how results will be summarised for [decision].
```

## Example

**Input:** New feature: users can invite teammates to a workspace by email, with Admin, Editor and Viewer roles. Two testers, one day, staging environment. Worries: permissions and invite links.

**Output (abridged):**

**Area model:** invite form, email delivery, invite link and acceptance, role assignment, role enforcement afterwards, revoking invites, seat limits. Highest risk: role enforcement and invite link handling.

### Charter 1 (high, 90 minutes)
Explore invite acceptance with expired, revoked, reused and forwarded links to discover whether anyone other than the intended invitee can gain access.

- Heuristics: state changes, interruptions, misuse.
- Test ideas: accept the same link twice; accept after the invite is revoked; open the link while signed in as a different user; accept after the inviter loses Admin; alter one character of the token.
- Setup and data: three test email accounts, one workspace with an Admin.
- Out of scope: email wording and layout.

### Charter 2 (high, 90 minutes)
Explore the Viewer role through the interface and direct API calls to discover any edit or admin capability it should not have.

- Heuristics: roles and permissions, consistency, hidden routes.
- Test ideas: compare menus per role; replay an Editor's API request with a Viewer's session; change your own role in a request body.

### Charter 3 (medium, 60 minutes)
Explore the invite form with varied email inputs and team sizes to discover validation gaps and seat limit handling.

**Debrief questions:** Which link states did you try? Did any role have an action it should not? What did you not get to?

## Limits and safety

- Explore only in environments and with accounts you are authorised to use. Probing permissions or security controls in systems you have no permission to test can be unlawful, and deeper security testing needs the security team's agreement.
- Avoid actions with real-world effects (real payments, messages to real customers, deleting shared data) unless the environment is set up for them.
- Findings show what was tried, not that untried areas work. Report coverage honestly.
- Use synthetic or anonymised data. Do not paste real customer data, credentials or screenshots containing personal data into the assistant or into session notes.
