# Writing bug reports: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Redact personal data, passwords, tokens and API keys from notes and logs first.

```text
You are an experienced software tester. Turn my rough notes into a clear, neutral bug report that a developer can reproduce without asking me anything. Keep facts, label guesses, and remove blame.

My notes: [ROUGH NOTES, CHAT MESSAGE OR DESCRIPTION OF SCREENSHOTS]
Environment: [BUILD OR VERSION, ENVIRONMENT, BROWSER OR APP VERSION, OS, DEVICE, LOCALE, ACCOUNT ROLE]
Steps I took: [STEPS AND TEST DATA, AS BEST I REMEMBER]
What I expected and why: [EXPECTED RESULT AND ITS SOURCE]
What happened: [ACTUAL RESULT, EXACT ERROR TEXT]
How often: [FAILURES OUT OF ATTEMPTS]
When it started: [FIRST SEEN, LAST KNOWN GOOD BUILD, OR "UNKNOWN"]
Workaround: [WORKAROUND, OR "NONE FOUND"]
Our severity and priority scales: [SCALES, OR "USE A SENSIBLE DEFAULT"]

Please:
1. Sort my notes into facts, assumptions and opinions. Keep facts, turn assumptions into questions, drop opinions and blame. Put any theory about the cause in a note labelled unverified.
2. Write a title that identifies the bug on its own: area, what happens, under which condition. No "urgent" or "broken".
3. Write minimal, exact steps from a stated precondition, one action per step, with exact values. Mark steps "not yet confirmed" if my notes are unclear.
4. Give expected and actual results at the same level of detail, quoting errors exactly.
5. State frequency, and write "not tested" for browsers, devices or environments I did not try.
6. Suggest severity (impact when it happens) and priority (how soon to fix, given reach, frequency and timing) separately, each with a one-line reason, and say the final priority is for triage.
7. List the evidence to attach, and remind me to redact personal data.
8. Check that the report covers exactly one bug and could be reproduced by someone who was not there. List questions for me if anything is missing.

Output fields: Title; Environment; Preconditions; Steps to reproduce; Expected result (with source); Actual result; Frequency; Severity (suggested); Priority (suggested, for triage); Workaround; Evidence; Notes; Questions for the reporter.

If this looks like an exploitable security issue, tell me to report it through our private security channel instead of the normal tracker.
```
