---
name: structuring-literature-reviews
description: Plans and structures a literature review from the sources a researcher supplies, with search strategy, inclusion criteria, synthesis matrix, themes and gaps. Use when a researcher, postgraduate student or analyst needs to scope a review, write a search string, decide inclusion and exclusion criteria, organise papers they have collected, group findings into themes, or identify gaps, without the assistant inventing any papers or citations.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Structuring literature reviews

Helps a researcher move from a question and a pile of sources to a review with a clear structure: how the literature was found, what was included and why, what the sources say when read together, and where the gaps are. The assistant organises and synthesises only what the researcher supplies, and marks every claim that needs checking against the source.

## When to use

- Starting a review chapter, review article, scoping review or evidence summary.
- Turning a research topic into searchable terms and a search string for databases.
- Organising notes on papers already collected into a synthesis matrix and themes.
- Restructuring a draft review that reads as one summary after another.

## When not to use

- Finding papers. The assistant must not generate references; use library databases, discovery tools and citation chaining.
- A full systematic review or meta-analysis intended for publication without following the relevant reporting guideline and protocol registration norms in the field, and ideally an information specialist.
- Judging the quality of studies the researcher has not read. Appraisal needs the full text.

## Inputs to ask for

1. The research question or aim, and the type of review (narrative, scoping, systematic, rapid, integrative).
2. Discipline and intended output (thesis chapter, journal article, report, grant background).
3. The sources collected so far, with the researcher's notes or abstracts. Full citations as the researcher recorded them.
4. Databases and other places available to search.
5. Constraints: date range, languages, geography, study designs, time available.
6. Any framework the field expects (for example PICO-style elements for clinical questions) or a supervisor's preferred structure.

## Steps

1. **Sharpen the question.** Restate it so its key concepts are explicit (population or context, phenomenon or intervention, outcome, setting). If it is too broad for the time available, suggest a narrower version and say what would be lost.
2. **Build the search strategy.** For each concept, list synonyms, spelling variants, related terms and broader or narrower terms. Combine with OR within a concept and AND across concepts. Suggest truncation and phrase searching, and note that syntax differs between databases, so the string must be adapted and tested in each. Recommend recording the date, database, string and number of results for every search.
3. **Draft inclusion and exclusion criteria.** Cover topic, population or context, study design, date range, language and publication type. Give a one-line reason for each criterion. Flag criteria that could bias the review (for example English only).
4. **Build the synthesis matrix** from the sources supplied. One row per source; columns for the question being reviewed (see [synthesis-matrix-template.md](synthesis-matrix-template.md)). Fill cells only from the researcher's notes or pasted text. Where information is missing, write "not in notes" rather than guessing.
5. **Identify themes across sources.** Read the matrix down the columns, not across the rows. Group sources by what they find, how they find it, or where they disagree. Name each theme as a claim ("Training effects fade without follow-up"), not a topic ("Training").
6. **Note agreement, conflict and quality.** For each theme, state where sources agree, where they conflict and possible reasons (method, sample, context, date). Mention study design limits the researcher has noted.
7. **Identify gaps.** Distinguish gaps in evidence (not studied), gaps in method (studied, but only one way), gaps in context (only some populations or settings) and gaps in theory. Only claim a gap relative to the sources supplied, and say the researcher must confirm it with a fuller search.
8. **Propose a structure.** An outline organised by themes or by an argued sequence, not by source. Suggest where the researcher's own study fits.
9. **Mark everything to verify.** Every claim attributed to a source gets a "[verify]" tag until the researcher has checked it against the full text. Never add authors, years, page numbers or DOIs that were not supplied.
10. **Self-check.** Confirm no source appears that the researcher did not provide, and every theme is supported by at least two sources or is labelled as resting on one.

## Output format

```markdown
**Review question:** ...
**Review type:** ...

**Search strategy**
| Concept | Terms and synonyms |
Draft string: (...) AND (...) AND (...)
Databases to search: ...   Record: date, database, string, results

**Inclusion and exclusion criteria**
| Criterion | Include | Exclude | Reason |

**Synthesis matrix:** (table, sources supplied only)

**Themes:** theme as claim, sources, agreement, conflict [verify]
**Gaps:** type, gap, sources it rests on
**Proposed outline:** ...
**To verify:** list of every attributed claim
```

## Example

**Input:** Question: "How does peer mentoring affect first-year university students' sense of belonging?" Narrative review for a master's dissertation. Six sources supplied with notes: three surveys, two interview studies, one programme evaluation.

**Output (abridged):**

**Search strategy**
| Concept | Terms and synonyms |
|---------|--------------------|
| Peer mentoring | "peer mentor*", "peer support", "student mentor*", buddy scheme |
| First-year students | "first-year", freshman, "transition to university", "new students" |
| Belonging | belonging, "sense of community", connectedness, "social integration" |

Draft string: ("peer mentor*" OR "peer support" OR "student mentor*") AND ("first-year" OR "transition to university") AND (belonging OR connectedness OR "social integration"). Adapt syntax for each database.

**Themes:**

1. Mentoring is associated with higher belonging in survey studies, but all three are cross-sectional, so direction is unclear (Source 1, 2, 4) [verify].
2. Interview studies suggest mentor-mentee match on background matters more than meeting frequency (Source 3, 5) [verify].

**Gaps:** Method: no longitudinal or comparison-group designs among the sources supplied. Context: all sources from single institutions. Confirm with a fuller search before claiming either gap.

## Limits and safety

- Never invent papers, authors, findings, quotations, page numbers or DOIs. If the researcher asks for references, say this skill works only from supplied sources and suggest how to search.
- Every attributed claim must be checked against the full text by the researcher. Abstracts and notes can mislead.
- Reporting standards and review methods differ between fields; follow the guideline your field, institution or target journal expects.
- This is a structuring aid. The intellectual judgement, synthesis and final writing remain the researcher's, within their institution's rules on AI use and academic integrity.
- Privacy: do not paste unpublished data, confidential peer review material, or identifiable participant information.
