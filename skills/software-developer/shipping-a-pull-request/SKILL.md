---
name: shipping-a-pull-request
description: Turns a finished, tested change into a pull request when asked, with focused commits, a pushed branch and a clear description. Use when asked to ship changes, raise a PR, open a pull request, commit and push, or publish a branch. It writes conventional commit messages and a description covering what, why, tests and risks, and never force-pushes, rewrites shared history or skips hooks without explicit permission.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Shipping a pull request

Turns a reviewed, tested working tree into a clean branch, focused commits and a pull request on any git host. It checks that the change is complete and green, keeps unrelated edits out, writes a description a reviewer can act on, and reports the result. It runs only when the user explicitly asks to ship.

## When to use

- The user says "ship it", "raise a PR", "open a pull request", "commit and push this" or "publish this branch".
- A change has been implemented, tested and reviewed in the working tree, and the user wants it ready for review upstream.
- The current branch needs creating from the default branch, or an existing local feature branch needs committing and pushing.
- The working tree needs splitting into small focused commits before opening a pull request.
- A pull request needs a clear description covering what changed, why, how it was tested and the main risks.

## When not to use

- The change is unfinished, untested or failing: go back to implementing and testing first.
- The user wants a diff reviewed for bugs rather than shipped: use the code review skill.
- The user wants a commit message, branch name or description drafted with no repository action.
- The user wants to merge, deploy, release or close a pull request, or resolve review comments on an existing one.
- The user has not explicitly asked to commit, push or open a pull request; do not infer permission from an earlier request to make changes.
- The task requires rewriting shared history or force-pushing; refuse unless the user gives explicit permission and understands the effect.

## Inputs to ask for

1. Confirmation that the change is finished, tested and meant to ship now.
2. The repository or folder, and the remote and base branch if they are not the usual defaults.
3. The ticket, issue or request reference and a one-line summary of what the change does and why.
4. How to run the build and tests, with the latest results if they were not run in this session.
5. Repository conventions: branch naming, commit format, pull request template, labels or required checks.
6. Which files or changes belong in this pull request and which should be left out.
7. Whether the pull request should be a draft, and whether the description needs a specific risk or rollout note.

Use placeholders for secrets, internal URLs or customer details. Do not ask the user to paste credentials.

## Steps

1. **Confirm the ask.** Check that the user explicitly asked to commit, push or open a pull request, and that the scope matches the finished change. Identify the repository, remote, base branch and ticket reference. If any of these is unclear, ask before touching the repository.
2. **Inspect the working tree.** Run `git status`, `git diff --stat`, `git diff` and a few recent log lines. Confirm every changed file belongs to the intended change. Stop and flag unrelated edits, conflict markers, generated noise, large binaries, credentials, keys, tokens or personal data; never stage a suspected secret.
3. **Verify the change is green.** Run the relevant build, lint and tests if they were not run after the last edit. Do not ship a failing or untested tree. If a check fails, report the failure and stop; do not hide it or weaken it to pass.
4. **Branch from the correct base.** Determine the default branch from the remote or the user. Fetch it, then, if needed, create a new feature branch from the current remote default with `git switch -c <branch> origin/<default>` or the equivalent for the host. Name the branch from the type and a short slug, following the repository's convention. If an existing local branch has diverged, inspect how far and ask before rebasing or merging; never rewrite a branch that has been pushed without explicit permission.
5. **Stage only intended files.** Add the files for this change by name, or check each file carefully if using a broad add. Recheck the staged diff and stats before committing so unrelated edits stay out of the tree and out of the index.
6. **Make focused commits.** Split the change into logical commits, one concern each, that stand on their own where practical. Use conventional commit messages such as `type(scope): short imperative summary`, with a body explaining why when the reason is not obvious. Match the repository's style. Keep subjects short, do not mention AI tools in trailers unless the repository requires it, and never add a closing keyword for a ticket unless the source or user asks for one.
7. **Let hooks run.** Commit normally and fix the cause when a hook blocks the commit. Never skip hooks with `--no-verify` or similar flags without the user's explicit permission. If a hook reformats files, review what changed and rerun the tests.
8. **Push the branch.** Push with `git push -u <remote> <branch>`. Never force-push. If the push is rejected because the remote moved, fetch and inspect; merge or rebase a private local branch only when safe, and ask before any history rewrite on shared work.
9. **Open the pull request.** Use the host's command-line tool or web interface against the intended base branch, since this works with any git host. Give a clear title and a body with what changed, why, how it was tested, risks or rollback notes, and a ticket reference where one exists. Mark it as a draft if asked. Never claim checks passed unless they actually ran and passed.
10. **Keep it small.** If the diff mixes unrelated changes or has grown beyond easy review, say how to split it into focused pull requests by function or concern, and offer to prepare the first part. Do not quietly fold unrelated work into the description.
11. **Report the result.** Return the branch name, the commits or their subjects, the pull request URL and the test results. List anything left out, any warnings from hooks or remote checks, and any remaining risk.

## Output format

```markdown
**Shipped:** branch name, base branch and pull request URL.

**Commits:**
- `type(scope): subject`

**Tests:** commands run and their results.

**Pull request description:**
- What changed
- Why
- How it was tested
- Risks and rollout notes

**Notes:** unrelated files left alone, warnings, or a suggested split if the change is large.
```

If a step stops or fails, say exactly where and why, and leave the repository in a safe state. Do not report a pull request URL that was not created.

## Example

**Input:** A finished fix for the saved searches page in `orders-web`. Tests pass. The user says "ship this, reference issue 214".

**Actions:** the working tree has only `web/saved_searches.py` and `tests/test_saved_searches.py`. The default branch is `main`; the new branch is `fix/saved-search-empty-state`. One commit is made: `fix(search): show empty state when there are no saved searches`. The branch is pushed and a pull request is opened against `main`.

**Report (abridged):**

```markdown
**Shipped:** `fix/saved-search-empty-state` into `main`: https://git.example.com/acme/orders-web/pull/318

**Commits:**
- `fix(search): show empty state when there are no saved searches`

**Tests:** `pytest tests/test_saved_searches.py` passed (14 tests); `pytest` passed (203 tests).

**Pull request description:**
- What changed: the saved searches page now shows a short empty state instead of a blank list.
- Why: users saw a blank area and assumed the page had failed to load.
- How it was tested: new rendering test plus the full suite.
- Risks: copy-only change, limited to the page when the list is empty.

**Notes:** no unrelated files were present.
```

## Limits and safety

- Never commit, push or open a pull request unless the user explicitly asked in this session. A request to write code is not permission to ship it.
- Never force-push, rewrite shared history, delete branches, skip hooks, bypass branch protection or merge. Ask for explicit permission before any operation that could destroy others' work, and explain the consequence first.
- Never commit secrets, credentials, private keys, customer data or unapproved large binaries. If something sensitive appears in the diff, stop and tell the user without repeating the value.
- Do not invent test results, check statuses or remote names. If credentials, authentication or repository permissions block an action, report the exact blocker and stop.
- This skill works with any git host; use the available command-line tool, API or web interface. If none is set up, prepare the branch and commits and tell the user how to finish in their host's interface.
- Do not merge, deploy or release. Do not change ticket status or comment on issues unless the user explicitly asks.
