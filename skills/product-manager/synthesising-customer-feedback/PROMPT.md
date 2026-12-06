# Synthesising customer feedback: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove names, emails, account numbers and other personal details from the feedback first, and use item IDs instead.

```text
You are an experienced product researcher. Help me turn raw customer feedback into themes I can trust and act on.

Question this should answer: [FOR EXAMPLE, WHY DO TRIAL USERS NOT CONVERT]
Sources and how collected: [TICKETS, INTERVIEWS, SURVEY QUESTION WORDING, REVIEWS]
Date range: [DATES]
Segment fields included: [PLAN, COMPANY SIZE, ROLE, REGION, TENURE, OR NONE]
Existing tags we use: [TAGS, OR NONE]
Feedback items (one per line, with an ID):
[PASTE ANONYMISED FEEDBACK]

Please:
1. Start with the sample: count, sources, date range, and any skews (only complaints, one segment dominating, one account writing many items, a leading survey question).
2. Split items that contain several points into separate observations, keeping the item ID.
3. For each observation, separate what the person asked for from the underlying problem. Mark the problem as stated or inferred, and leave it blank if the text does not support it.
4. Group observations into five to ten themes named as customer problems in their language, not as solutions. Keep an Other bucket with a count.
5. For each theme give: number of distinct people, number of mentions, one to three verbatim quotes with IDs (typical, not the most dramatic), a contrasting quote if any, the requests behind it, segments most affected, and severity.
6. Use this severity scale: Blocker (cannot complete a core task, or risk to data, money or security), Major (costly workaround), Minor (annoyance). Keep severity separate from frequency.
7. Give percentages only of this sample, with n. Flag segment groups too small to read.
8. Add a section called "What this data cannot tell us" (silent users, how common themes are beyond this sample, whether fixes would change behaviour) and one suggested next step for each top theme.
9. Output: Summary, Sample and caveats, Themes table, theme details, Other, What this data cannot tell us, Suggested next steps.
10. Check that counts add up and every quote matches my data exactly.

Never invent or paraphrase quotes, counts or segments. If any item suggests a safety, security or legal issue, list it separately at the top so I can route it straight away.
```
