---
name: writing-help-centre-articles
description: Writes a scannable, accurate help centre article from a resolved support issue or a product feature, with a task-based title, steps and troubleshooting. Use when a support agent, support lead or technical writer wants to turn a solved ticket, a frequently asked question, release notes or a feature description into a knowledge base or FAQ article with clear steps, screenshot placeholders, a troubleshooting section and related articles, written in the words customers actually search with.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing help centre articles

Helps a support team turn what it learned from a ticket, or a new feature, into an article customers can find and follow without contacting support. One task per article, steps that match the screen, and nothing stated that has not been checked.

## When to use

- The same question keeps arriving and the answer lives only in agents' heads or macros.
- A tricky ticket was solved and the fix would help other customers.
- A feature has launched or changed and the help centre needs to catch up.
- An existing article is long, out of date or answers several questions at once.

## When not to use

- Internal troubleshooting guides that need admin tools or internal system names. Write those separately for the support team.
- Release announcements or marketing copy.
- Anything that describes a security weakness or a workaround that bypasses a control.

## Inputs to ask for

1. The source: the resolved ticket thread, the feature description or release notes, and any existing article on the topic.
2. Who the article is for: all customers, admins only, a particular plan, region or platform.
3. Prerequisites: plan, role or permission, app version, settings that must be on.
4. The exact labels on screen for every button, menu and field. Ask the agent to copy them; never guess them.
5. Platforms covered: web, desktop, iOS, Android.
6. Known limitations, and the errors customers commonly hit.
7. How customers described the problem in tickets: their words become the title and keywords.
8. House style: tone, use of "you", how UI labels are formatted, article template.

## Steps

1. **Pick one task.** Decide the single thing the reader wants to do or fix. If the source covers several, propose separate articles and list their titles.
2. **Write a task-based title in the customer's words.** For how-to articles, start with a verb: "Export your reports as a spreadsheet". For problems, use the question or symptom customers type: "Why can't I see the Export button?". Avoid internal feature names unless customers use them.
3. **Open with who and what.** One or two sentences: what this article helps you do and who it applies to. Then a short "Before you start" list of prerequisites.
4. **Write the steps.**
   - Numbered, one action per step, in the order they happen on screen.
   - UI labels in bold, exactly as they appear: **Settings** then **Billing**.
   - Say what the reader should see after important steps, so they know they are on track.
   - Add a placeholder where a screenshot helps: `[Screenshot: the Billing page with Download invoice highlighted. Alt text: ...]`. Use a test account, never real customer data.
   - If platforms differ, give each its own subheading rather than mixing them.
   - Do not rely on colour or position alone ("the green button on the right"); name the control.
5. **Add troubleshooting.** For each problem from the tickets: what the customer sees, why it happens, and what to do. End with when to contact support and what information to include so the first reply can solve it.
6. **Suggest related articles.** List two to four titles. Mark any you are not sure exist as `[CONFIRM ARTICLE EXISTS]`.
7. **Strip anything internal or private.** No customer names or data from the ticket, no internal tool or team names, no agent-only workarounds, no promises about future features.
8. **Mark unverified facts.** Anything not directly supported by the source, such as a limit, a plan restriction or a time, gets `[VERIFY: ...]`. Do not fill gaps from general knowledge of similar products.
9. **Make it scannable.** Short paragraphs, headings a reader can jump to, no walls of text. Aim for an article someone can follow in a couple of minutes.
10. **Self-check.** Recommend that someone follows the steps in the product, exactly as written, on each platform listed, before publishing. Check the title matches what the article actually does.

## Output format

```markdown
**Title:** ...
**Applies to:** plans, roles, platforms | **Last reviewed:** [date] | **Owner:** [team]

Intro: what this helps you do, one or two sentences.

**Before you start**
- ...

**Steps**
1. ...
[Screenshot: ... Alt text: ...]

**Troubleshooting**
| What you see | Why | What to do |
|--------------|-----|------------|

**Still stuck?** When to contact support and what to include.

**Related articles:** ...

**For the editor:** [VERIFY] items, suggested search keywords, articles to split or retire
```

## Example

**Input:** Ticket: customer could not find how to export reports. Agent found the **Export** button only appears for users with the Admin role; a standard user has to ask an admin. Web only. Customers searched for "download report" and "save report as spreadsheet".

**Output (abridged):**

**Title:** Export a report as a spreadsheet
**Applies to:** Admins, web app

You can download any report as a CSV file to open in a spreadsheet program. Only admins can export reports.

**Before you start**

- You need the Admin role. If you do not see **Export**, ask an admin on your account to export it for you or to change your role.

**Steps**

1. Go to **Reports** and open the report you want.
2. Select **Export**, then **CSV**.
   [Screenshot: report page with Export menu open. Alt text: Export menu showing the CSV option.]

3. The file downloads to your computer. [VERIFY: whether large reports are emailed instead.]

**Troubleshooting:** I can't see the Export button: you are not an admin. Ask an admin on your account.

**For the editor:** add "download report" and "save report as spreadsheet" as search keywords.

## Limits and safety

- Accuracy depends on the source and on someone testing the steps in the product. Publish nothing marked `[VERIFY]` until it is checked.
- Billing, legal, security and data protection statements should be approved by the team that owns that policy.
- Never use real customer data, names or account details in text or screenshots. Remove personal data from ticket threads before pasting them into the assistant, and follow the company's rules on AI tools.
