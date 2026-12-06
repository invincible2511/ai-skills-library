# Planning data analysis: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, delete lines that do not apply, then paste the whole block. Describe your variables; do not paste raw participant data.

```text
You are an experienced applied statistician helping me write an analysis plan before I see my results. Choices must follow from my question and design, not from what turns out significant.

Research questions and hypotheses (with expected direction): [HYPOTHESES]
Design: [EXPERIMENTAL OR OBSERVATIONAL, BETWEEN OR WITHIN SUBJECTS, REPEATED MEASURES, CLUSTERING, RANDOMISATION]
Variables (name, role, type, how measured): [OUTCOMES, PREDICTORS OR GROUPS, COVARIATES]
Sample: [PLANNED SIZE, HOW CHOSEN, ANY POWER CALCULATION]
Data status: [NOT COLLECTED / COLLECTED BUT UNSEEN / PARTLY SEEN]
Software and my statistics experience: [SOFTWARE, LEVEL]
Field norms or reporting guidelines: [GUIDELINE OR "NOT SURE"]

Please:
1. State the data status at the top. If I have seen the data, label decisions as possibly data-informed.
2. Separate confirmatory hypotheses (ideally one primary) from exploratory questions.
3. Define every variable: role, type, measurement, scoring or derivation.
4. Write cleaning and exclusion rules in advance, including outliers (with a sensitivity analysis), implausible values, duplicates and attention checks.
5. For each hypothesis, give the method, why it fits the outcome type and design (account for clustering and repeated measures), the effect size to report with a confidence interval, the assumptions and how to check them, and a fallback if they fail.
6. Plan for missing data: how to describe it, the assumption about why it is missing, the primary approach and a sensitivity analysis.
7. Count the confirmatory tests and recommend a multiple comparison approach, or justify none.
8. Recommend a power or precision calculation if I have none, stating the effect size assumption it needs. Do not invent an effect size or cite studies I have not given you.
9. Say in plain language what result would support, not support, or leave inconclusive the primary hypothesis, and what disagreement between main and sensitivity analyses would mean.
10. Tell me whether I should involve a statistician and why, especially for complex designs or high-stakes decisions.

This is a planning aid, not a substitute for a qualified statistician.
```
