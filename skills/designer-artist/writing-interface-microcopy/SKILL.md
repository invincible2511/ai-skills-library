---
name: writing-interface-microcopy
description: Writes interface text such as buttons, empty states, error messages, confirmations and onboarding hints, with options and character counts for each string. Use when a designer, writer or developer needs UI copy, microcopy or UX writing, a clearer error message, a button label, tooltip, placeholder, toast, dialogue or empty state, or wants existing interface strings rewritten to be shorter, accessible and consistent with a product voice.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing interface microcopy

Produces the small pieces of text that help people use a product: labels, buttons, errors, confirmations, empty states and hints. Each string gets a few options with character counts and a recommendation, so the designer can pick quickly and the copy stays consistent across screens.

## When to use

- A screen or flow needs its text written or rewritten.
- An error message is vague ("Something went wrong") and support keeps getting the same question.
- A team wants consistent wording for the same action across the product.
- A string has to fit a tight space (a button, a toast, a mobile tab) without losing meaning.

## When not to use

- For legal, privacy, consent, cookie, financial or medical wording. Draft for readability if asked, but the final text must be approved by the people responsible for compliance.
- For marketing pages and long-form help articles. Those need a different structure and length.
- As a substitute for testing. Words that seem clear to the team can still confuse users.

## Inputs to ask for

Ask for anything missing. If the user cannot provide a voice guide, propose a short one and confirm it.

1. The product and who uses it, in a sentence or two.
2. The screen or moment: what the user is trying to do, what triggered this text, and what happens next.
3. The string type: button, title, body, error, empty state, confirmation, success, tooltip, placeholder, onboarding hint.
4. Space limits: character limit or width, number of lines, platform (web, iOS, Android, desktop).
5. Voice guidelines or examples of existing copy, plus terms already in use (glossary).
6. Languages the product is translated into, if any.
7. Any facts the string must state: limits, deadlines, what is lost, how to get help.

## Steps

1. **Understand the moment.** Write one line describing the user's state: what they want, what just happened, how they probably feel. A failed payment and a first login need different tones from the same voice.
2. **Set the voice, then the tone.** If there is no guide, propose three traits (for example: plain, calm, helpful) and one thing to avoid. Voice stays the same; tone shifts with the situation. Errors, warnings and destructive actions are calm and direct, never jokey.
3. **Use the user's words.** Describe outcomes in terms of what the user sees and wants, not system internals. "We could not save your changes" beats "Write operation failed". Keep error codes only when they help support, and put them last.
4. **Apply the pattern for the string type.**
   - **Buttons and links:** start with a verb and say what happens ("Delete project", "Send invoice"). Avoid "OK", "Yes" and "Submit" where a specific verb fits. In a confirmation, the button repeats the action named in the title. Link text makes sense out of context; never "click here".
   - **Errors:** say what happened, why if it helps, and what to do now. Do not blame the user, do not use vague catch-alls on their own, and place field errors next to the field.
   - **Empty states:** say what this space is for, why it is empty, and the one action that fills it.
   - **Confirmations of destructive actions:** name the thing, state the consequence and whether it can be undone. Do not ask "Are you sure?" with no detail.
   - **Success messages:** confirm what happened and where the result is. Keep them short; they are often missed.
   - **Onboarding hints and tooltips:** one idea each, dismissible, and only for things the interface cannot make obvious on its own.
   - **Placeholders:** never use them as the only label; they disappear when typing starts and are often low contrast. Use them for an example format.
5. **Write for accessibility.** Short sentences and common words. Do not rely on colour, position or shape ("tap the green button", "see the right"). Give icon-only buttons a text label for screen readers. Avoid all capitals for anything longer than a word or two. Note for developers when a message must be announced to assistive technology or linked to its field.
6. **Plan for translation.** Avoid idioms, puns and slang. Do not build sentences by joining fragments in code; word order changes between languages. Handle plurals properly rather than "1 file(s)". Leave room, because many languages need noticeably more space than English.
7. **Offer options with counts.** For each string give two or three options with character counts including spaces, and recommend one with a reason. Flag anything over the limit. Note when part of the string is variable (a file name, a person's name) so the count is a minimum.
8. **Keep a glossary.** Record the terms chosen (sign in or log in, delete or remove, project or workspace) and use them everywhere. Flag existing strings that conflict.
9. **Self-check.** Read each string aloud. Can a user act on it without the rest of the screen? Does it fit? Is anything blaming, vague, technical or cute in a stressful moment? No exclamation marks in errors or warnings. Same term for the same thing throughout.

## Output format

```markdown
**Moment:** user wants ..., just happened ..., likely feeling ...
**Voice:** trait, trait, trait; avoid ...

| String | Option | Text | Chars | Notes |
|--------|--------|------|-------|-------|

**Recommended:** option and reason, per string
**Glossary:** term used / term avoided
**Notes for design and development:** variables, announcements, field links
**Questions:** facts or limits still to confirm
```

## Example

**Input:** Team file-sharing tool for small studios. Two moments: deleting a project that has files, and an upload that fails because the file is over the 50 MB limit. Error toasts allow 80 characters. Voice: plain and calm. Product uses "project", not "folder".

**Output (abridged):**

**Moment (delete):** user is tidying up; mild risk of deleting the wrong project and losing shared files.

| String | Option | Text | Chars | Notes |
|--------|--------|------|-------|-------|
| Dialogue title | A | Delete this project? | 20 | Safe if the name is shown in the body |
| Dialogue title | B | Delete "Spring catalogue"? | 26 | Names the thing; variable length |
| Body | A | This deletes the project and its 24 files for everyone. You can't undo this. | 76 | File count is a variable |
| Primary button | A | Delete project | 14 | Repeats the action in the title |
| Secondary button | A | Cancel | 6 | |
| Upload error | A | Couldn't upload report.pdf. Files must be 50 MB or smaller. Try compressing it first. | 85 | Over the 80 limit |
| Upload error | B | Couldn't upload report.pdf. Files must be 50 MB or smaller. | 59 | File name is variable; 49 plus the name |
| Upload error | C | This file is over 50 MB. Compress it or choose a smaller file. | 62 | Does not say which file |

**Recommended:** Title B, because naming the project prevents deleting the wrong one. Upload error B: it names the file and the limit; put "Try compressing it" in the help link if space runs out with long file names.

**Glossary:** project (not folder), delete (not remove, for permanent actions).

## Limits and safety

- Legal, consent, privacy, financial and medical text must be approved by the responsible people; requirements differ by country and sector.
- Do not write deceptive patterns: buttons that shame people for declining ("No, I like paying more"), hidden cancellation paths, pre-ticked consent, or wording that makes a choice look different from what it does.
- Character counts are not pixel widths. Proportional fonts and translations change the space needed, so check strings in the real layout.
- Never state product facts you have not been given (limits, prices, deadlines, recovery periods). Use [placeholders] and list them as questions.
- Do not paste real user data, support tickets with personal details, or logs containing names, emails or IDs. Anonymise examples.
