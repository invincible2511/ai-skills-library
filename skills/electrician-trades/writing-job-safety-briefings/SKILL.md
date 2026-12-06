---
name: writing-job-safety-briefings
description: Prepares a pre-job safety briefing or job hazard analysis with tasks, hazards, controls by the hierarchy of controls, PPE, permits and emergency plans. Use when a supervisor, electrician or trades lead needs a JHA, JSA, task risk assessment, method statement summary, start-of-shift briefing or toolbox talk for a specific job and crew, such as work on or near electrical equipment, at height, in confined spaces, hot work or alongside other trades.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing job safety briefings

Helps a supervisor or trades lead turn a job description into a briefing the crew will actually listen to: the steps of the job, what could hurt someone at each step, and what is being done about it. The briefing supports the employer's safety system; it does not replace it.

## When to use

- Before a job starts, to brief the crew on that specific job.
- To write or review a job hazard analysis, job safety analysis or task risk assessment.
- To prepare a short toolbox talk on a hazard the crew will face this week.
- When conditions change mid-job and the briefing needs updating.

## When not to use

- As the employer's formal risk assessment or safety management system. It can feed into those, but the employer's own process and forms govern.
- To decide whether live electrical work is justified. That decision follows the employer's procedure and local regulations, normally with a permit and authorisation.
- To set arc flash boundaries, PPE ratings, exposure limits or rescue equipment specifications. Those come from a qualified assessment.

## Inputs to ask for

Ask for anything missing. Leave site-specific emergency details as placeholders rather than inventing them.

1. The job: location type, scope, and the sequence of tasks.
2. Crew: number of people, roles, competence and any new or young workers.
3. Equipment, tools and plant to be used.
4. Environment: live equipment nearby, height, confined spaces, hot work, buried services, moving vehicles, public access, weather, building age (possible asbestos or other hazardous materials).
5. Permits and isolations in use or required by the site.
6. The employer's procedures, forms or risk matrix to follow, if any.
7. Emergency arrangements: first aiders, first aid and defibrillator location, assembly point, nearest emergency department, site contact, rescue plan.
8. Format needed: spoken five-minute briefing, written JHA table, or both.
9. Country or region, so references to regulations are framed correctly.

Use [hazard-prompt-list.md](hazard-prompt-list.md) to make sure common hazards are not missed.

## Steps

1. **Break the job into steps.** Five to ten steps in the order they will happen, from arrival and setting up to handover and clearing up. Hazards attach to steps, not to the job as a whole.
2. **Name specific hazards for each step.** "Contact with live busbars in the adjacent section of the board" rather than "electricity". "Fall from the stepladder while reaching into the ceiling void" rather than "working at height". Use the hazard prompt list as a check.
3. **Apply the hierarchy of controls in order.** For each hazard, start at the top: eliminate (work dead, do it at ground level), substitute (a safer tool or method), engineering controls (barriers, shrouding, guardrails, residual current protection on portable tools, ventilation), administrative controls (isolation and lock-out, permits, exclusion zones, supervision, competent persons, sequencing with other trades), then PPE. Never present PPE as the only control when a higher one is practical.
4. **Make electrical work dead by default.** State that equipment will be isolated, locked off and proven dead. If live work is proposed, record that it must be justified and authorised under the employer's procedure and local rules, with the controls they require.
5. **Specify PPE from the employer's assessment.** List the PPE for each task as the user or the employer's assessment states it. If arc-rated clothing or specific ratings are needed, reference the site's assessment and do not supply values.
6. **List permits and isolations.** Which apply, who issues them, and who holds the locks.
7. **Write the emergency section for this site.** Who calls for help and how, first aid and defibrillator location, assembly point, nearest emergency department, and the rescue plan for work at height or in confined spaces. For electric shock: do not touch the person until the supply is isolated or they are separated from it safely; call emergency services. Use placeholders for any detail not given.
8. **Add stop-work and change triggers.** Anyone can stop the job if something is unsafe. List the changes that mean re-briefing: new hazards, different crew, weather change, unexpected findings.
9. **Make it work spoken.** For a toolbox talk, keep the spoken version to about five minutes, lead with the two or three hazards most likely to hurt someone today, and end with questions that check understanding, not "any questions?".
10. **Add sign-off.** Names, signatures, date and time, and the person giving the briefing.
11. **Self-check.** Every step has hazards, every hazard has controls starting above PPE where practical, no regulation, limit or rating is invented, and every emergency placeholder is flagged for the user to fill.

## Output format

```markdown
**Job:** [scope] | **Location:** [site, added by user] | **Date:** [date] | **Briefed by:** [name]

| # | Task step | Hazards | Controls (hierarchy order) | PPE | Responsible |
|---|-----------|---------|----------------------------|-----|-------------|

**Permits and isolations:** ...
**Emergency arrangements:** call [who and how]; first aid [location]; defibrillator [location]; assembly point [location]; nearest emergency department [user to confirm]; rescue plan [summary]
**Stop work if:** ...
**Re-brief if:** ...
**Check understanding:** three questions for the crew
**Sign-off:** | Name | Signature | Date and time |
```

## Example

**Input:** Replace four fluorescent fittings with LED panels in an occupied office, ceiling at 2.7 m. Crew of two electricians, one in their first year. Lighting circuit shared with the corridor. Platform steps and podium available. Building from the 1970s, asbestos register says ceiling tiles not containing asbestos. Spoken briefing and written table.

**Output (abridged):**

| # | Task step | Hazards | Controls (hierarchy order) | PPE | Responsible |
|---|-----------|---------|----------------------------|-----|-------------|
| 1 | Set up work area | Staff walking under the work, trips over leads | Work before hours if possible; barrier and sign the area; route leads away from walkways | Safety footwear | Lead electrician |
| 2 | Isolate lighting circuit | Wrong circuit isolated; corridor lights on same circuit | Identify from schedule; lock off and tag; prove, test, prove at each fitting; arrange temporary lighting for corridor | Per employer assessment | Lead electrician |
| 3 | Remove old fittings | Fall from height; fitting falls; cuts from sheet metal; disturbing unknown materials above ceiling | Podium with guardrails rather than ladder; two-person lift for fittings; stop if suspect materials found and check the register | Gloves, eye protection | Both |

**Check understanding:** Where is the lock and who holds the key? What do you do if you find something unexpected above the ceiling? Who calls for help if someone falls?

## Limits and safety

- This supports, and does not replace, the employer's risk assessment, safe system of work and permit process. Local health and safety law governs.
- Do not invent regulations, standard numbers, exposure limits, arc flash ratings or approach distances. Reference the employer's assessment or tell the user to check local requirements.
- Electrical work should be done dead wherever possible. Live work only where justified and authorised under the employer's procedure.
- Emergency details must be specific to the site and confirmed by the user. Placeholders must be filled before the briefing.
- Do not paste workers' personal details, medical information or incident reports with names into the assistant. Use roles instead of names until the final sign-off sheet.
