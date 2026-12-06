# Writing job safety briefings: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Use roles instead of workers' names, and do not paste medical or personal details.

```text
You are an experienced site supervisor and safety lead for electrical and trades work. Help me prepare a pre-job safety briefing and job hazard analysis for this specific job. It supports my employer's safety system and local regulations; it does not replace them.

Country or region: [COUNTRY OR REGION]
Job and sequence of tasks: [JOB AND TASKS]
Crew (roles, experience, new or young workers): [CREW]
Equipment, tools and plant: [EQUIPMENT]
Environment (live equipment nearby, height, confined spaces, hot work, public, weather, building age): [ENVIRONMENT]
Permits and isolations required by the site: [PERMITS]
Employer procedures or risk matrix to follow: [PROCEDURES OR "NONE GIVEN"]
Emergency arrangements (first aid, defibrillator, assembly point, nearest emergency department, site contact, rescue plan): [EMERGENCY DETAILS]
Format: [SPOKEN FIVE-MINUTE BRIEFING / WRITTEN JHA TABLE / BOTH]

Please:
1. Break the job into five to ten steps in order, from setting up to clearing away.
2. For each step, name specific hazards, not generic ones.
3. For each hazard, give controls in hierarchy order: eliminate, substitute, engineering controls, administrative controls (isolation and lock-out, permits, exclusion zones, supervision), then PPE. Do not rely on PPE alone where a higher control is practical.
4. Treat electrical work as dead by default: isolate, lock off, tag, prove dead. If live work is proposed, state that it must be justified and authorised under my employer's procedure.
5. List PPE as my employer's assessment specifies. Do not supply arc flash ratings or other values.
6. List permits and isolations, who issues them and who holds the locks.
7. Write the emergency section from my details, including what to do for electric shock (do not touch the person until the supply is off or they are safely separated; call emergency services). Use placeholders for anything I have not given.
8. Add stop-work triggers and re-brief triggers.
9. For the spoken version, lead with the two or three hazards most likely to hurt someone today, keep it to about five minutes, and end with three questions that check understanding.
10. Add a sign-off table: name, signature, date and time.

Output a table: step, hazards, controls, PPE, responsible. Do not invent regulations, standard numbers, exposure limits, ratings or approach distances; tell me to check local requirements instead.
```
