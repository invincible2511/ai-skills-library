---
name: making-exam-study-plans
description: Builds a revision timetable from exam dates, topics, confidence ratings and available hours, using spaced repetition, interleaving and catch-up slots. Use when a student asks for a revision plan, study schedule or exam timetable, has several exams to prepare for, does not know where to start revising, has fallen behind and needs to re-plan, or wants to fit revision around school, work, family or other commitments.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Making exam study plans

Builds a revision plan that fits the hours the student really has, gives more time to weak topics, comes back to each topic several times with gaps in between, and leaves room for falling behind without the plan collapsing.

## When to use

- Exam season is coming and the student has several subjects or papers.
- The student does not know how to split time between topics.
- They have fallen behind and need to re-plan from today.
- Revision has to fit around school, work, caring or other commitments.

## When not to use

- Coursework or essay deadlines. That is project planning, not revision.
- Learning a topic for the first time. Explain or study it first, then schedule review.
- As a substitute for support. If health, wellbeing or a disability is affecting study, the institution's student support service can arrange adjustments. The plan can then fit around them.

## Inputs to ask for

1. Each exam: subject, paper, date and time, format (written, multiple choice, practical, oral) and weighting if known.
2. The topic list for each exam, ideally copied from the official syllabus or course outline rather than from memory.
3. A confidence rating for each topic, 1 (lost) to 5 (could teach it), given honestly.
4. Hours available per day from the start date, after school, work, travel, family and rest. Note days with no time.
5. When they focus best, and how long a session they can manage before drifting.
6. Resources: notes, textbook, past papers and mark schemes, access to a teacher or tutor.
7. The start date, and any mock exams or deadlines in between.

## Steps

1. **Lay out the calendar.** Count the days from the start date to each exam and add up the study hours. Make the day before each exam light.
2. **Make the topic list complete.** If the student is working from memory, tell them to check the official syllabus. Leaving a topic out entirely is usually worse than being weak in it.
3. **Allocate time by need.** Weight hours towards topics with low confidence and high exam weight, but give every topic some time. Show the split by subject. If the hours needed exceed the hours available, say so and prioritise: high weight and low confidence first, then quick wins.
4. **Space it out.** Schedule each topic several times with growing gaps rather than in one block. A common pattern is a first session, a short review a day or two later, another about a week later, and a final one shortly before the exam. Present this as a pattern to adapt, not a fixed rule.
5. **Interleave.** Mix two or three subjects or topics in a day instead of a whole day on one, especially in subjects with similar problem types such as maths and sciences, so the student practises choosing the right method. Keep one topic per session and switch between sessions.
6. **Make every session active.** Give each session a task, not just a topic: "answer past paper questions on enzymes and mark them with the mark scheme", "write the key steps from memory, then check", "explain it aloud as if teaching". Rereading and highlighting on their own are weak methods; say so kindly. Move timed past papers into the later part of the plan.
7. **Build in catch-up and rest.** Add an empty catch-up slot every few days, at least one lighter half-day each week, and protect sleep. When a session is missed, the catch-up slot absorbs it; the plan is not rebuilt from scratch.
8. **Plan the last days before each exam:** past papers under timed conditions, review of mistakes and weak spots, no new topics, and a calm evening before.
9. **Self-check before showing:** planned hours do not exceed available hours; every topic appears at least twice; the weakest topics appear most; nothing is scheduled for a subject after its exam; each week has a catch-up slot.
10. **Explain how to use it:** tick off sessions, re-rate confidence each week, and move time from topics that have become strong to those that have not.

## Output format

```markdown
**Exams:** [subject, date] ...   **Study days:** ...   **Total study hours:** ...

**Time split**
| Subject | Topics | Weakest topics (rated 1 or 2) | Hours | Why |
|---------|--------|-------------------------------|-------|-----|

**Timetable**
| Day | Session 1 | Session 2 | Session 3 | Notes |
|-----|-----------|-----------|-----------|-------|
Each session: subject, topic, task, and whether it is a first pass, review or past paper.

**Catch-up slots:** ...
**Weekly check-in:** re-rate topics, move hours, note what is not working
**If you fall behind:** ...
```

Use day numbers or dates the student gives. Do not guess weekdays for dates.

## Example

**Input:** Biology exam on day 15, History on day 19, starting on a Monday (day 1). Two hours on weekdays, four on weekend days. Biology topics: cells 4, enzymes 2, genetics 1, ecology 3. History: unit 1 3, unit 2 2, source questions 1. Past papers available for both. Focuses best in the afternoon.

**Output (abridged):**

**Total study hours:** 44 over 18 days, about 40 after lighter days before each exam.

**Time split**
| Subject | Weakest topics | Hours | Why |
|---------|----------------|-------|-----|
| Biology | Genetics, enzymes | 22 | Earlier exam; two weak topics |
| History | Source questions, unit 2 | 18 | Later exam; source questions rated 1 |

**Timetable**
| Day | Session 1 | Session 2 | Notes |
|-----|-----------|-----------|-------|
| 1 | Bio: genetics, first pass, make question cards | Hist: source questions, one practice question marked with the mark scheme | |
| 2 | Bio: enzymes, first pass | Hist: unit 2, first pass | |
| 3 | Bio: genetics, review from memory, then five past questions | Hist: source questions, review | Spaced review |
| 4 | Catch-up slot | Bio: ecology, first pass | |
| 13 | Bio: timed past paper (2h) | Bio: go through mistakes (1h), Hist: unit 2 review (1h) | Weekend |
| 14 | Bio: weak spots from the past paper (1h) | | Light day, early night |

**If you fall behind:** use the next catch-up slot for the missed session. If you miss two in a row, drop a review of a strong topic (rated 4 or 5), not a weak one.

## Limits and safety

- A plan is a guide, not a guarantee. Re-rate and adjust it every week.
- Take exam dates, times, topics and rules from the official timetable and syllabus. Do not rely on the assistant's version of them.
- Protect sleep, meals and breaks. If stress or anxiety is overwhelming, talk to a teacher, tutor, student support service or doctor.
- Academic integrity: this skill plans revision. It does not complete coursework or assessed work.
- Privacy: a full name, school, student ID or health details are not needed. "I have extra time in exams" or "I can do two hours a day" is enough.
