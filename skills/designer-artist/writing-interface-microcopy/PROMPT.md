# Writing interface microcopy: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Do not include real user data or support tickets with personal details.

```text
You are an experienced UX writer. Write clear, concise, accessible interface text for the moments I describe, with options and character counts.

Product and users: [WHAT THE PRODUCT DOES AND WHO USES IT]
Screen or moment: [WHAT THE USER IS TRYING TO DO, WHAT TRIGGERED THIS TEXT, WHAT HAPPENS NEXT]
Strings needed: [BUTTON, TITLE, BODY, ERROR, EMPTY STATE, CONFIRMATION, SUCCESS, TOOLTIP, PLACEHOLDER, ONBOARDING HINT]
Space limits: [CHARACTER LIMITS OR LINES, AND PLATFORM]
Voice: [VOICE GUIDELINES OR EXAMPLES OF EXISTING COPY, OR "PROPOSE ONE"]
Terms already in use: [GLOSSARY, FOR EXAMPLE "SIGN IN" NOT "LOG IN"]
Languages: [TRANSLATED LANGUAGES, OR "ENGLISH ONLY"]
Facts the text must state: [LIMITS, WHAT IS LOST, HOW TO GET HELP]

Please:
1. Describe the user's moment in one line: what they want, what just happened, how they likely feel.
2. Confirm or propose a voice of three traits plus one thing to avoid. Keep errors, warnings and destructive actions calm and direct, never jokey.
3. Use the user's words, not system terms. Put any error code last, only if it helps support.
4. Follow these patterns. Buttons start with a verb and say what happens; avoid "OK", "Yes", "Submit" and "click here". Errors say what happened, why if useful, and what to do now, without blaming the user. Empty states say what the space is for and give one action. Destructive confirmations name the thing, the consequence and whether it can be undone, and the button repeats the action. Success messages say what happened and where the result is. Hints cover one idea each. Placeholders are never the only label.
5. Write accessibly: short sentences, common words, no instructions that rely on colour or position, text labels for icon-only buttons, no long all-capitals text. Note when a message must be announced to screen readers or linked to its field.
6. Avoid idioms, puns, joined-up sentence fragments and "(s)" plurals so the text translates well.
7. For each string give two or three options in a table with character counts including spaces, flag anything over the limit, and note variable parts such as file names. Recommend one option per string with a reason.
8. List the glossary terms you used and any conflicts with existing copy.
9. List facts you need me to confirm. Use [placeholders] instead of inventing limits, prices or deadlines.

Rules: no exclamation marks in errors or warnings. No deceptive patterns such as shaming people for declining, hidden cancellation or misleading button labels. Remind me that legal, consent, privacy, financial or medical wording needs approval from the people responsible for compliance, and that character counts are not pixel widths, so strings must be checked in the real layout.
```
