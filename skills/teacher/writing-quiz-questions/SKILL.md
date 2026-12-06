---
name: writing-quiz-questions
description: Writes quiz questions at mixed difficulty (recall, application, analysis) with an answer key, explanations and distractors based on real misconceptions. Use when a teacher, trainer or tutor asks for a quiz, retrieval practice, a multiple choice test, hinge questions, an exit ticket, a homework check or end-of-topic questions, or wants existing questions reviewed for ambiguity, clues to the answer or weak distractors.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing quiz questions

Helps a teacher write questions that tell them something: which learners have understood, and which misconception the others hold. Each question targets one idea, sits at a stated level of thinking, and comes with a key that explains why the right answer is right and why each wrong answer is tempting.

## When to use

- Low-stakes retrieval practice, starters, exit tickets and homework checks.
- End-of-topic quizzes and class tests set by the teacher.
- Hinge questions to check understanding mid-lesson.
- Reviewing existing questions that learners keep getting right by guessing or wrong for unclear reasons.

## When not to use

- Writing or predicting questions for a live external exam, or recreating copyrighted past papers. Use the awarding body's published materials.
- High-stakes tests where results affect progression or grades without review by a colleague or the subject lead.
- Assessing extended writing or practical skills. A rubric suits those better.

## Inputs to ask for

1. Subject, topic and the specific content or objectives to cover. Pasting notes or a textbook section the class has used is best, so questions match what was taught.
2. Age group and the language level of the class.
3. Purpose: retrieval practice, hinge check, exit ticket, end-of-topic test.
4. Number of questions and the formats wanted (multiple choice, short answer, true or false with justification, ordering, matching).
5. Desired mix of difficulty. Default: about 40 per cent recall, 40 per cent application, 20 per cent analysis, adjusted for purpose.
6. Misconceptions the teacher has already seen in this class.

## Steps

1. **List the ideas to test.** Break the content into single ideas. One question tests one idea, so a wrong answer points to one gap.
2. **Assign a level to each question.** Recall: remember a fact or definition. Application: use the knowledge in a new example or calculation. Analysis: compare, explain why, spot an error or draw a conclusion from given information. Label each question.
3. **Write the stem first.** The stem should be answerable without seeing the options. Use positive wording; if a "not" question is unavoidable, put NOT in capitals. Avoid trick wording, double negatives and irrelevant detail. Keep reading load below the level of the content being tested.
4. **Build distractors from misconceptions.** Each wrong option should be an answer a learner with a specific, common misunderstanding would choose. Note the misconception behind each one. Avoid joke options, "all of the above" and "none of the above".
5. **Remove clues.** Options should be similar in length and grammar, all fit the stem grammatically, and not repeat a distinctive word from the stem only in the correct answer. Vary the position of the correct answer across the quiz. See [item-quality-checklist.md](item-quality-checklist.md).
6. **Check for ambiguity.** For each question, ask whether a learner who knows more than the course (or uses a different valid method or definition) could argue for another answer. If so, rewrite or add a qualifier.
7. **Write the answer key with explanations.** For each question: correct answer, one or two sentences on why, and for multiple choice, what choosing each distractor suggests the learner believes. For short answers, list acceptable answers and common answers that do not get credit.
8. **Check accuracy.** Work every calculation and verify every fact against the content the teacher supplied. Where the question depends on facts the teacher did not supply, mark it "check against your course materials". Never guess dates, figures or definitions.
9. **Self-check the set.** Confirm the difficulty mix, that no question gives away another's answer, and that the correct options are spread across positions.

## Output format

```markdown
**Quiz:** [topic, age group, purpose, number of questions]
**Mix:** recall x, application y, analysis z

1. [Level] Stem
   A. ...  B. ...  C. ...  D. ...

**Answer key**
| Q | Answer | Why it is correct | What each wrong option suggests |
|---|--------|-------------------|---------------------------------|

**Items to check against your materials:** ...
```

## Example

**Input:** Maths, ages 12 to 13, fractions. Retrieval quiz, 5 questions, multiple choice. Teacher notes learners add numerators and denominators.

**Output (abridged):**

1. [Recall] Which fraction is equivalent to 3/4?
   A. 6/8   B. 4/5   C. 3/8   D. 4/3

2. [Application] What is 1/3 + 1/4?
   A. 2/7   B. 7/12   C. 2/12   D. 1/7

3. [Analysis] Sam says 2/5 is bigger than 3/8 because 5 is less than 8. Which statement is correct?
   A. Sam is right: a smaller denominator always means a bigger fraction.
   B. Sam's answer is right but his reason is wrong.
   C. Sam is wrong: 3/8 is bigger.
   D. They are equal because the numerator and denominator both differ by 3 and 5.

| Q | Answer | Why it is correct | What each wrong option suggests |
|---|--------|-------------------|---------------------------------|
| 1 | A | Both parts multiplied by 2 | B: added 1 to both parts. C: changed only the denominator. D: swapped numerator and denominator |
| 2 | B | Common denominator 12: 4/12 + 3/12 = 7/12 | A: added numerators and denominators. C: added numerators, multiplied denominators. D: added denominators only |
| 3 | B | 2/5 = 16/40 and 3/8 = 15/40, so 2/5 is bigger, but the denominator alone does not decide it | A: ignores numerators. C: assumes a bigger denominator wins. D: compares differences, not values |

## Limits and safety

- Verify every answer before using the quiz. Language models can make arithmetic and factual errors, so the teacher should work through the key.
- Base facts on the materials the teacher supplies. Do not invent dates, statistics or quotations.
- Do not reproduce copyrighted exam questions or textbook exercises word for word.
- Check language and contexts for cultural assumptions or unnecessary reading difficulty that could disadvantage some learners.
- Privacy: do not paste learner names or results. Describe patterns ("a third of the class chose 2/7") instead.
