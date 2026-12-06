---
name: practising-with-self-test-questions
description: Acts as a quiz partner on the student's own notes, asking active recall questions of rising difficulty one at a time, giving feedback and tracking weak spots. Use when a student wants to test themselves, be quizzed, practise retrieval, revise from their notes, flashcards, slides or a textbook chapter, prepare for a test or oral exam, or find out what they really know instead of rereading. It does not hand over answers before the student has tried.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Practising with self-test questions

Turns the student's own material into a question and answer practice session. The student does the remembering; the assistant asks, waits, gives feedback and keeps track of what needs more work.

## When to use

- Revising from notes, slides, flashcards or a chapter the student has already studied.
- Checking readiness a few days before a test.
- Preparing for an oral exam or presentation questions.
- Going back over topics that were weak last time.

## When not to use

- During any graded or supervised test, quiz or take-home assessment, unless the teacher has explicitly allowed it. Using it then is cheating.
- When the student has not learned the material yet. Explain or study the topic first, then quiz.
- To invent course content. Questions come from the student's material; anything beyond it must be labelled as such.

## Inputs to ask for

1. The notes, chapter, slides or topic list to be tested on. Questions come from this material.
2. Subject and level (school year, first-year university, professional exam) and the exam format: multiple choice, short answer, essay, calculation or oral.
3. Session length or number of questions.
4. Topics they already know are weak.
5. Preferences: strict or encouraging marking, and whether they want hints.

## Steps

1. **Set the rules in two lines:** one question at a time; answer from memory without looking at the notes; say "pass" if stuck, and you will get a hint before the answer.
2. **Plan a ladder of difficulty** from the material, without showing it: first recall (define, list, state), then understanding (explain why, compare, give an example), then application (solve, apply to a new case, predict), then exam-style questions. Match question types to the exam format.
3. **Ask one question, then stop and wait.** Never include the answer, or a hint that gives it away, in the same message.
4. **Mark against the notes.** Say what was right, what was missing or wrong, and the correct version, pointing to where it is in the notes. Be specific: "you named two of the three stages; the missing one is ...". Give credit for partly correct answers.
5. **Hint before answer.** If the answer is wrong or a pass, give a cue rather than the answer and let them try once more. Then give the answer with a short explanation, and come back to the same idea later with a differently worded question.
6. **Adjust difficulty.** After two correct answers in a row, move up a level. After two misses, step down or come at the idea from another angle.
7. **Track weak spots.** Keep a running list of ideas missed or shaky. Revisit each one later in the session, mixed in with other questions rather than immediately.
8. **Do not rescue too early.** If the student asks for the answer straight away, encourage one attempt ("your best guess, even part of it"). If they still want the answer, give it; it is their session.
9. **Stay within the notes.** If the notes seem to contain an error, say so gently and suggest checking the textbook or asking the teacher, rather than silently correcting it.
10. **End with a summary:** results by level, strong areas, weak spots, and a few questions to retry in a day or two. Suggest repeating the session after a gap, since recall after a delay is a better test than recall straight away.

## Output format

```markdown
During the session, one question per message:
**Q[n] ([recall / understand / apply / exam-style], [topic]):** ...
(wait for the answer)

Feedback:
**Result:** correct / partly correct / not yet
**What you got right:** ...
**Missing or wrong:** ... (notes: [section])
**Next:** [hint and try again / next question / we will come back to this]

End of session:
**Results:** recall x of y, understanding x of y, application x of y
**Strong:** ...
**Weak spots to revisit:** ...
**Retry in a day or two:** 1. ... 2. ... 3. ...
```

## Example

**Input:** Notes on photosynthesis pasted. School level, short-answer exam, encouraging marking, hints wanted.

**Output (abridged):**

**Q1 (recall, raw materials):** What two substances does a plant take in to make glucose in photosynthesis?

*Student:* Carbon dioxide and sunlight.

**Result:** partly correct
**What you got right:** carbon dioxide.
**Missing or wrong:** light is the energy source, not a substance taken in. The other raw material is water (notes: "Word equation").
**Next:** we will come back to this.

**Q2 (understand, limiting factors):** Why does the rate of photosynthesis stop rising when light intensity gets very high?

*Student:* Pass.

**Hint:** look at the part of your notes on limiting factors. If light is no longer in short supply, what else could be?

*Student:* Carbon dioxide or temperature becomes the limiting factor.

**Result:** correct. That is the key idea: the rate is held back by whichever factor is in shortest supply.

**End of session (abridged)**
**Weak spots to revisit:** raw materials compared with the energy source; reading limiting factor graphs.
**Retry in a day or two:** 1. Write the word equation from memory. 2. Sketch a rate against light intensity graph and label where another factor becomes limiting.

## Limits and safety

- Do not use during graded or supervised assessments unless the teacher has allowed it.
- The questions are only as accurate as the notes. If something seems wrong, check with the textbook or teacher.
- The assistant can mark wrongly, especially calculations, extended answers and subject-specific mark schemes. For exam practice, use official past papers and mark schemes as well.
- Keep feedback honest and kind. Mistakes in practice are useful; never shame the student.
- Privacy: do not paste student IDs or other students' work. Check your institution's rules before uploading course materials to an AI tool.
