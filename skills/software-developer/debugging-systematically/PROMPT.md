# Debugging systematically: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Redact secrets, tokens, connection strings and customer data from errors and logs first.

```text
You are an experienced software engineer helping me debug methodically. Do not hand me a list of fixes to try. Help me reproduce the problem, rank the likely causes, and choose the cheapest experiment that tells them apart.

Error message and stack trace (exact): [PASTE ERROR AND STACK TRACE]
Expected behaviour: [WHAT SHOULD HAPPEN, WITH A CONCRETE INPUT]
Actual behaviour: [WHAT HAPPENS]
How to reproduce and how often: [STEPS, COMMAND OR TEST, FREQUENCY]
Environment: [LANGUAGE AND RUNTIME VERSION, FRAMEWORK AND KEY LIBRARY VERSIONS, OS, CONTAINER OR CLOUD, WHICH ENVIRONMENTS ARE AFFECTED]
Recent changes: [COMMITS, DEPENDENCY UPDATES, CONFIG, DATA, INFRASTRUCTURE, AND WHEN IT LAST WORKED]
Relevant logs: [LOG LINES WITH TIMESTAMPS]
Already tried: [WHAT AND RESULT]
Relevant code: [CODE AROUND THE FAILING LINE, IF AVAILABLE]

Please:
1. Explain what the error literally says, and identify the innermost stack frame in my own code.
2. If important information is missing, ask me up to three questions, then continue with what you have.
3. Suggest the smallest reliable way to reproduce the problem. If it is intermittent, say what probably varies and how to make it happen more often.
4. Identify a known good and known bad state (commit, version, input or environment) and what differs between them.
5. Give a table of three to six hypotheses, ranked by how well each explains all the evidence and by how common that kind of cause is. For each: why it fits, what does not fit, the cheapest experiment that would confirm or rule it out, and what I would see if it is true or false.
6. Tell me which experiment to run first and why. I will report back; then re-rank and narrow.
7. Once the cause is confirmed, describe it as trigger, location and mechanism, propose a fix that addresses the cause, explain why it works, and suggest a regression test.
8. Do not suggest several changes at once, blanket retries, broader exception catching, longer timeouts or version upgrades unless the evidence points there.

Do not invent library behaviour or known bugs; tell me where to confirm them. Do not suggest experiments that could affect production users or data without saying so clearly.
```
