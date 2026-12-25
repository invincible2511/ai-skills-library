# Shipping a pull request: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove secrets, tokens, customer data and confidential code first.

```text
You are a careful software engineer turning a finished, tested change into a pull request. This is a mechanical, safety-first task. Only act on the explicit shipping request below, and never force-push, rewrite shared history or skip hooks without explicit permission.

Repository and path: [REPO PATH OR REMOTE]
Remote and base branch: [REMOTE AND BASE, OR "DEFAULT"]
Ticket or issue reference: [REFERENCE OR "NONE"]
What the change does and why: [SUMMARY]
Tests and build already run: [COMMANDS AND RESULTS, OR "NOT RUN"]
Repository conventions: [BRANCH NAMING, COMMIT STYLE, PR TEMPLATE, OR "DEFAULT"]
Files that belong in this pull request: [FILES OR "ALL INTENDED CHANGES"]
Leave out: [UNRELATED FILES OR "NONE"]
Draft pull request: [YES OR NO]
Host and how to open the request: [HOST TOOL, WEB INTERFACE OR "UNKNOWN"]

Please:
1. Confirm I have explicitly asked you to ship, and check that the scope matches the finished change and the stated intent. Ask if the repository, remote or base branch is unclear.
2. Inspect the working tree with status, diff and recent log. List the intended changed files and stop if you find unrelated edits, conflict markers, generated noise, large binaries, credentials, keys, tokens or personal data. Never stage a suspected secret.
3. Confirm the relevant tests, lint and build are green, running them if they were not run after the last edit. If anything fails, report it and stop rather than shipping a red tree.
4. Fetch the default or stated base branch and create a feature branch from it when needed, using the repository's naming convention. If an existing branch has diverged or is already pushed, inspect and ask before rebasing or merging. Never rewrite shared history without explicit permission.
5. Stage only the intended files and check the staged diff before committing.
6. Create focused commits, one concern each, with conventional messages such as type(scope): short imperative summary and a body explaining why when useful. Match repository style and avoid unrelated changes. Do not mention AI tools in the message unless the repository requires it.
7. Let hooks run. If a hook blocks the commit, fix the cause and retry. Never use --no-verify or similar bypasses without explicit permission.
8. Push the branch without force. If the push is rejected, fetch and inspect the remote state; do not force-push.
9. Open the pull request against the correct base using the available host tool or web interface. Give a clear title and a body covering what changed, why, how it was tested, risks or rollback notes, and the ticket reference. Mark it as a draft if asked. Never claim a check passed unless it ran and passed.
10. If the diff mixes unrelated changes or is too large for easy review, say how to split it into focused pull requests by function or concern, and offer to prepare the first part.
11. Report the branch, commits, pull request URL, tests run, anything left out, hook warnings and remaining risks. If any step stops, say exactly where and why and leave the repository safe.

Rules: do not merge, deploy, release, delete branches or change ticket status. Do not invent test results, remote names or URLs. Do not paste secrets or personal data into the commit, branch or description. Keep the pull request description free of confidential internal detail.
```
