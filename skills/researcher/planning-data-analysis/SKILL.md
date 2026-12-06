---
name: planning-data-analysis
description: Writes a data analysis plan before results are seen, covering hypotheses, variables, cleaning rules, methods, assumptions, missing data and multiple testing. Use when a researcher or analyst needs a statistical analysis plan, pre-registration draft, analysis section for a protocol or grant, help choosing a test for their design and data type, or wants to decide in advance what results would change their conclusions.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Planning data analysis

Helps a researcher decide how data will be analysed before looking at the results, so that choices are driven by the question and design rather than by what turns out significant. The plan links each hypothesis to a variable, a method and its assumptions, and sets the rules for cleaning, missing data and multiple testing in advance.

## When to use

- Writing a pre-registration, protocol, statistical analysis plan or the methods section of a grant.
- Choosing an analysis method for a planned study or a dataset not yet analysed.
- Agreeing analysis rules with co-authors or a supervisor before data collection ends.
- Applied work (evaluations, experiments, A/B tests) where decisions will rest on the results.

## When not to use

- Running the analysis or interpreting output. This plans; it does not compute.
- Justifying an analysis after the results are known. If data have been seen, say so in the plan and label the analysis exploratory.
- Clinical trials, regulatory submissions, safety-critical or other high-stakes decisions without a qualified statistician. Use this to prepare for that conversation, not replace it.

## Inputs to ask for

1. Research questions and hypotheses, including the expected direction if any.
2. Design: experimental or observational, between or within subjects, repeated measures, clustering (pupils in classes, patients in clinics), randomisation.
3. Variables: outcome(s), predictors or groups, covariates, with type for each (continuous, ordinal, binary, categorical, count, time to event) and how measured.
4. Sample: planned size, how it was chosen, any power calculation already done.
5. Data status: not yet collected, collected but unseen, or partly seen.
6. Software and the researcher's comfort with statistics.
7. Field norms or reporting guidelines the researcher must follow.

## Steps

1. **Record the data status first.** State at the top whether the data have been seen. If they have, label anything decided now as potentially data-informed.
2. **Separate confirmatory from exploratory.** List the primary hypothesis (ideally one), any secondary hypotheses, and exploratory questions. Only confirmatory hypotheses get firm decision rules.
3. **Define every variable operationally.** For each: name, type, how it is measured or derived, units, and any scoring (for example reverse-coded items, how a scale total is computed).
4. **Write data cleaning rules in advance.** Exclusion criteria for participants, rules for implausible values, how outliers are defined and handled (and a sensitivity analysis with and without them), attention-check rules for surveys, and how duplicates are detected. Every rule must be decided before seeing outcome data.
5. **Match methods to the design and data.** For each hypothesis, give the method, why it fits the outcome type and design, and the effect size to report with a confidence interval. Account for clustering and repeated measures rather than treating observations as independent. Prefer one model that answers the question over many separate tests.
6. **List assumptions and how to check them.** For each method, list its assumptions (for example independence, distribution of residuals, equal variances, linearity, proportional hazards) and how they will be checked. Name the fallback method if an assumption fails, decided now.
7. **Plan for missing data.** State how missingness will be described, what is assumed about why data are missing, the primary approach (for example complete-case only if justified, or multiple imputation), and a sensitivity analysis under a different assumption.
8. **Handle multiple comparisons.** Count the tests behind the confirmatory claims. Choose a correction method suited to the goal (controlling the family-wise error rate or the false discovery rate) or justify why none is needed. Exploratory results are reported as such, without claims of confirmation.
9. **Check sample size.** If no power or precision calculation exists, recommend one for the primary analysis, stating the effect size it assumes and where that assumption comes from. Do not invent an effect size.
10. **Decide what would change the conclusions.** For the primary hypothesis, write in plain language what result would support it, what would not, and what would be inconclusive. List the sensitivity analyses and what it would mean if they disagree with the main result.
11. **Recommend expert review** where stakes are high, the design is complex (multilevel, longitudinal, causal inference from observational data), or the researcher is unsure.
12. **Self-check.** Every hypothesis has a variable, method, assumption check and decision rule. Nothing in the plan depends on seeing the outcome data.

## Output format

```markdown
**Data status:** not collected / collected, unseen / partly seen (details)

**Hypotheses**
| ID | Hypothesis | Confirmatory or exploratory | Direction |

**Variables**
| Variable | Role | Type | Measurement and derivation |

**Cleaning and exclusion rules:** ...

**Analysis by hypothesis**
| ID | Method | Why it fits | Effect size and interval | Assumptions and checks | Fallback |

**Missing data:** description, assumption, primary approach, sensitivity analysis
**Multiple comparisons:** number of tests, method, justification
**Sample size:** calculation or recommendation
**What would change conclusions:** support / not support / inconclusive; sensitivity analyses
**Recommend statistician review:** yes or no, and why
```

## Example

**Input:** Two-arm trial of a reading intervention in 20 primary classes (10 intervention, 10 control, randomised by class). Outcome: reading score at end of year, continuous. Baseline score available. Data not yet collected.

**Output (abridged):**

**Data status:** not collected.

**Hypotheses:** H1 (confirmatory): pupils in intervention classes have higher end-of-year reading scores than controls, adjusting for baseline.

| ID | Method | Why it fits | Effect size and interval | Assumptions and checks | Fallback |
|----|--------|-------------|--------------------------|------------------------|----------|
| H1 | Multilevel linear model, pupils within classes, baseline score as covariate | Randomised by class, so pupils in a class are not independent; continuous outcome | Adjusted mean difference and standardised effect, 95% interval | Residuals roughly normal (plots); class-level variance estimated; linearity of baseline relationship | Robust standard errors, or a class-level analysis of means |

**Missing data:** report missing outcome by arm; primary analysis under a missing-at-random assumption using multiple imputation including baseline and class; sensitivity analysis with complete cases.

**Sample size:** with only 20 classes, power depends heavily on between-class variation. Recommend a cluster-adjusted calculation with a statistician before recruitment.

**Recommend statistician review:** yes, cluster-randomised design.

## Limits and safety

- This is a planning aid, not statistical advice. For high-stakes, clinical, regulatory or policy decisions, involve a qualified statistician.
- Do not invent effect sizes, prior results or references to support assumptions. Ask the researcher for their sources.
- Changing the plan after seeing data is sometimes necessary; record every deviation and the reason, and report it.
- Reporting standards and pre-registration expectations differ between fields and journals. Follow those that apply.
- Privacy: do not paste raw participant data or identifiable details. Variable names, types and summary descriptions are enough to plan.
