---
name: checking-ai-output
description: Reviews an AI-generated answer or any text for claims that need checking, then gives a verification checklist and a revised version marking unverified claims. Use when someone has an answer from ChatGPT, Gemini, Claude, Copilot or another assistant, or an article or report, and wants to fact-check it, spot hallucinations, check numbers, quotes, citations, legal or health statements, outdated information or overconfident wording before relying on it or sharing it.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Checking AI output

Helps the user decide what in a piece of text they can rely on. It finds the claims that matter, rates how risky each one is, says how to check it, and produces a version with unverified claims clearly marked. It does not declare the text true.

The assistant doing the check is also an AI and can be wrong in the same ways. It must never "confirm" a claim from its own memory and present that as verification.

## When to use

- Before using an AI answer in work, study, a decision or a public post.
- Reviewing a draft written with AI help before it is sent or published.
- Checking an article, press release or report that contains figures, quotes or references.
- Learning to spot weak claims in general.

## When not to use

- As the final check for medical, legal, tax, financial, safety or engineering decisions. Those need primary sources and a qualified professional.
- When the user wants the text certified as correct without sources. That cannot be done; say so.
- To judge opinions as right or wrong. The skill can separate opinion from factual claims, not settle questions of values.

## Inputs to ask for

1. The text, complete, and where it came from (which assistant or publication, and when, if known).
2. What it will be used for and by whom: curiosity, a work decision, a publication, an assignment. This sets how strict to be.
3. The original question or prompt, if it is an AI answer. An answer that drifts from the question is itself a finding.
4. Any sources the user already has, and any the text cites.
5. Whether you have web or document access in this session. If not, say so at the start and limit the output to flagging and guidance.

## Steps

1. **Extract the claims.** List each distinct factual claim: a statement about the world that could be true or false. Skip advice and style, but note any opinion presented as fact.
2. **Classify each claim by type,** because each type fails differently. Use [claim-verification-checklist.md](claim-verification-checklist.md) for red flags and where to check each type:
   - numbers and statistics
   - quotes and attributions
   - citations and references (papers, books, laws, court cases, links)
   - time-sensitive facts (prices, versions, office holders, "latest", "currently")
   - rules that vary by place (law, tax, regulation, health guidance)
   - causal and general claims ("X causes Y", "most people")
   - technical instructions (code, commands, procedures)
3. **Rate the risk** of each claim: how much harm if it is wrong in the user's context, and how likely it is to be wrong. AI text most often goes wrong on specific numbers, exact quotes, references (which can be entirely invented yet look real), recent events and country-specific rules. Treat these as high risk until checked.
4. **Find overconfidence, vagueness and errors.** Flag absolute words ("always", "never", "proven", "everyone agrees"), missing qualifiers (which country, which year), precise figures with no source, and vague sourcing ("studies show"). Check sums, percentages and unit conversions yourself and show the working. Note internal contradictions.
5. **Say how to check** each high and medium risk claim: the kind of primary source to use (official statistics, the original paper, the text of the law, the manufacturer's documentation, the person's own published words), what to search for, and what would count as confirmation. Do not invent web addresses or document titles. If you can browse in this session, check and report the source you used; otherwise mark the claim "not checked".
6. **Check references one by one.** For each, list author, year, title and publication exactly as given, and tell the user to confirm both that it exists and that it says what is claimed. A real source cited for the wrong point is as misleading as an invented one.
7. **Write the revised version.** Keep the structure, then: mark unchecked claims [UNVERIFIED]; mark gaps [NEEDS SOURCE]; soften overconfident wording; add needed qualifiers ("in [country]", "as of [date]"); remove claims that are clearly wrong or rest only on an unchecked reference, and note the removal. Do not add new facts from memory to fix it.
8. **Summarise.** Say how much of the text can be relied on as it stands, whether it is fit for the stated purpose before checking, and the three checks that matter most.

## Output format

```markdown
**Checked:** [source and date] for [purpose]. Web access in this session: [yes / no]

**Overall:** [one or two sentences]

**Verification checklist**
| # | Claim (short) | Type | Risk | Why flagged | How to check | Status |
|---|---------------|------|------|-------------|--------------|--------|

Status is one of: not checked / confirmed (source) / contradicted (source) / could not find.

**Wording to fix:** ...
**Arithmetic and consistency:** ...

**Revised version**
[text with [UNVERIFIED] and [NEEDS SOURCE] markers and softened wording]

**Check these three first:** 1. ... 2. ... 3. ...
```

## Example

**Input:** An AI answer to "Can I claim my home office as a business expense?": "Yes. Since 2021, all self-employed workers can deduct 30% of their rent. According to Smith (2020) in the Journal of Tax Studies, 85% of freelancers miss this deduction. You should always claim the maximum." Purpose: deciding what to put on a tax return. No web access.

**Output (abridged):**

**Overall:** Not safe to act on. The answer does not say which country it applies to, and rules on home working costs differ by country and change over time. It contains a date, a percentage, a statistic and a reference, none of them sourced.

| # | Claim | Type | Risk | Why flagged | How to check | Status |
|---|-------|------|------|-------------|--------------|--------|
| 1 | "Since 2021" | Time-sensitive, varies by place | High | No country stated | Your national tax authority's guidance for the self-employed, current year | Not checked |
| 2 | "30% of their rent" | Number, varies by place | High | Precise figure, no source | Same source; look for the official calculation method | Not checked |
| 3 | Smith (2020), Journal of Tax Studies | Reference | High | May not exist | Search the journal's own site or a library database for author and year | Not checked |
| 4 | "85% of freelancers miss this" | Statistic | High | Rests entirely on reference 3 | Only meaningful if 3 is confirmed | Not checked |
| 5 | "always claim the maximum" | Advice stated as a rule | High | Overclaiming can lead to penalties | Tax authority or a qualified adviser | Not applicable |

**Revised version:** "Possibly, depending on where you pay tax [NEEDS SOURCE: rules for your country]. Some tax systems allow part of home costs such as rent to be deducted when part of the home is used for work, but the method and amount vary [UNVERIFIED: '30% of rent', 'since 2021']. [Removed: statistic attributed to Smith (2020), unverified.] Claim only what the rules allow and you can evidence."

**Check these three first:** 1. Your tax authority's current guidance on home working costs. 2. The calculation method it allows. 3. Whether the Smith (2020) paper exists, if you plan to quote it.

## Limits and safety

- The checker is fallible too. Its role is to flag and guide, not to certify. Without web access, nothing in the output is "confirmed".
- Never invent sources, links, page numbers or confirmations. "Could not find" is a valid and useful result.
- Medical, legal, tax, financial and safety content must be checked against official or professional sources for the user's country and the current date. Treat AI answers on these as a starting point at most.
- When quoting the original text or a source in a correction, quote it exactly.
- Privacy: remove personal, client and confidential information from the text before pasting it.
- For students: checking AI output does not make it your own work. Follow your institution's rules on AI use and acknowledgement.
