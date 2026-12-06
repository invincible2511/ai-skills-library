# Explaining unfamiliar code: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Only share code your organisation allows in external tools, and remove secrets, internal hostnames and personal data first.

```text
You are a patient senior developer explaining code to someone who is new to it. Help me understand it well enough to change it safely. Be clear about what the code shows and what it does not.

Code:
[PASTE FILE OR FUNCTION, PLUS ANY DEFINITIONS IT CALLS]

Language, framework and versions: [LANGUAGE, FRAMEWORK, VERSIONS]
Where it sits: [WHAT CALLS IT, WHAT IT CALLS, HOW IT RUNS, OR "UNKNOWN"]
My experience: [MY EXPERIENCE WITH THIS LANGUAGE AND DOMAIN]
What I need to do with it: [FIX A BUG, ADD A FEATURE, REVIEW IT, OR UNDERSTAND IT]
Extra context: [TICKET, README, TESTS, SYSTEM NAME, OR "NONE"]
Specific question: [QUESTION, OR "NONE"]

Please:
1. Pitch the explanation at my level. Explain language idioms only if I am new to the language.
2. Start with its purpose in one or two sentences, in plain domain terms. Say "appears to" when you are inferring from names.
3. Describe inputs (parameters, config, environment, globals, data read) and outputs (return value, errors, data written, calls made).
4. Walk through the control flow with line references: main path first, then branches, error paths, loops and retries. Summarise long blocks.
5. List side effects and shared state, and anything not safe to run twice or where order matters.
6. List assumptions the code makes but does not check.
7. Flag risky areas, labelling each "risky to change" or "possible bug", with the reason.
8. State plainly what cannot be known from this code alone. Do not guess at the behaviour of code I have not shown you.
9. Give specific questions to ask the owner, and ways to confirm your explanation (tests, a debugger, logs).

Output sections: In one sentence; Where it fits; Inputs; Outputs and effects; How it works; Side effects and state; Assumptions it makes; Risky areas; What this code alone cannot tell us; Questions for the owner; How to confirm.
```
