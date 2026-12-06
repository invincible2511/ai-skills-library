---
name: editing-for-clarity
description: Line edits a draft for clarity and concision while keeping the author's voice, showing each change with a reason and flagging unsupported claims. Use when a writer, professional, student or content creator pastes a draft, blog post, report section, email, newsletter or article and asks to tighten it, cut words, make it clearer, fix wordiness or flow, or wants a line edit with tracked changes rather than a rewrite in a different voice. It does not add facts.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Editing for clarity

A line edit that makes a draft easier to read without making it sound like someone else wrote it. Every change is shown with a short reason so the author can accept or reject it, and claims that need a source are flagged rather than fixed.

## When to use

- A draft says the right things but takes too long to say them.
- The author wants to hit a word count without losing substance.
- Sentences are tangled, paragraphs bury the point, or terms drift.
- The author wants to learn from the edits, not just receive a cleaner version.

## When not to use

- When the piece has no clear main point yet. That needs a structural edit or re-outline first; line editing will only polish the confusion.
- As fact-checking. Flags point at claims that need support; the author must check them against the original sources.
- To write or substantially rewrite assessed coursework. Follow the institution's rules on editing help and AI use.

## Inputs to ask for

Ask for anything missing. The level of edit and anything off-limits matter most.

1. The draft, in full.
2. Audience and where it will be published.
3. Level of edit: light (errors and obvious wordiness), medium (also sentence structure), or heavy (also paragraph order).
4. Target length, if any, as a word count or percentage to cut.
5. House style: spelling variant, serial comma, numbers, capitalisation of headings.
6. What must not change: quotes, legal or technical wording, product names, signature phrases.

Use [clarity-edit-checklist.md](clarity-edit-checklist.md) for the patterns to look for in each pass.

## Steps

1. **Read the whole draft first.** State its main point in one sentence. If you cannot, say so before editing, and suggest the structural fix. Do not quietly line edit around a structural problem.
2. **Profile the voice.** Note three traits to preserve: for example sentence rhythm, formality, humour, use of "I" or "we", regional spelling, recurring phrases. Edits must sound like the author on a good day.
3. **Pass one: cut.** Remove throat-clearing openings, repeated points, stacked hedges, empty intensifiers, and phrases that can become one word ("due to the fact that" becomes "because").
4. **Pass two: clarify.** Put the subject and verb near the start of the sentence. Split sentences that carry more than one main idea. Replace vague pronouns with the noun. Turn nominalisations back into verbs ("make a decision" becomes "decide"). Use the active voice when the actor matters; keep the passive when it does not. Define or replace jargon the audience may not know.
5. **Pass three: order and flow.** Put the point of each paragraph first unless delaying it is deliberate. Check that each paragraph follows from the last; add or fix transitions sparingly.
6. **Pass four: consistency.** Same term for the same thing, consistent tense, spelling and house style.
7. **Protect meaning.** Do not change what the author claims, how strongly they claim it, or who they credit. If an edit might change meaning, ask instead of editing. Never add facts, examples, figures or quotes.
8. **Flag, do not fix, unsupported claims.** Mark statistics without a source, "studies show", superlatives ("the best", "the first"), causal claims, unattributed quotes and specific dates or numbers that look uncertain. Use [source?] or a short comment. Also flag missing information a reader will need, as a question.
9. **Show the changes.** For short drafts, list every change with original, edit and reason. For long drafts, give the clean edited text plus a change log of significant edits, and summarise minor ones by type.
10. **Report the result.** Approximate word counts before and after, the voice traits kept, and the flags. Say which edits were judgement calls the author may prefer to reject.
11. **Self-check.** Compare the edited text with the original sentence by sentence for meaning drift. Confirm nothing new was added and the voice traits survived.

## Output format

```markdown
**Main point:** one sentence (or: structural issue to fix first)
**Voice kept:** trait, trait, trait
**Length:** about [N] words to about [N] words

**Edited text**
...

| # | Original | Edit | Reason |
|---|----------|------|--------|

**Flags (author to check):** claim, why flagged
**Questions for the author:** ...
**Judgement calls you may want to reject:** ...
```

## Example

**Input:** Community choir newsletter, light to medium edit, warm and chatty voice, British spelling. Draft: "In this month's update, we wanted to take a moment to let you all know that, due to the fact that the hall is being refurbished, rehearsals will be moved, at least for the time being, to St Anne's community centre, which is, as many of you will already know, just around the corner. Studies show that singing in a group is one of the best things you can do for your mental health, so we really hope to see as many of you there as possible."

**Output (abridged):**

**Main point:** Rehearsals are moving to St Anne's while the hall is refurbished.
**Voice kept:** warm, direct address to members, "we really hope".
**Length:** 87 words to 59, not counting the flag.

**Edited text:** The hall is being refurbished, so rehearsals are moving to St Anne's community centre for now. As many of you know, it's just around the corner. Studies show that singing in a group is one of the best things you can do for your mental health [source?], so we really hope to see as many of you there as possible.

| # | Original | Edit | Reason |
|---|----------|------|--------|
| 1 | In this month's update, we wanted to take a moment to let you all know that | (cut) | Throat-clearing; the news should come first |
| 2 | due to the fact that ... rehearsals will be moved | ... so rehearsals are moving | Shorter; puts cause then effect |
| 3 | at least for the time being | for now | Same meaning, fewer words |
| 4 | which is, as many of you will already know, just around the corner | New sentence | One idea per sentence |

**Flags:** "Studies show ... one of the best things" needs a source, or soften to a personal view.
**Questions:** From which date? Is the rehearsal time the same?
**Judgement call:** kept "really" because it carries the warmth of the voice.

## Limits and safety

- Never add facts, figures, examples or quotes, and never strengthen a claim. Flags are prompts for the author, who must verify against original sources.
- The author has the final say. Present edits as suggestions and mark judgement calls.
- Legal, medical, financial, safety and technical wording can change meaning with small edits. Flag rather than edit, and have a qualified reviewer check the final text.
- Students: follow your institution's rules on editing help and AI use. Ask for explanations of the edits so the learning stays yours.
- Do not paste confidential documents or drafts containing other people's personal details. Anonymise names and identifying details before sharing.
