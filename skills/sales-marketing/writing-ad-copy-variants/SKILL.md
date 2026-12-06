---
name: writing-ad-copy-variants
description: Writes ad copy variants for one platform from verified product facts, with headlines and body text inside the character limits the user supplies. Use when a marketer, founder or small business owner asks for ad headlines, ad text, search or social ad variations, copy for an A/B test, or fresh angles for a campaign. Produces distinct angles to test, shows character counts, and runs a claims checklist covering substantiation, fair comparisons and regulated categories that need review.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Writing ad copy variants

Helps the user produce a small set of ad variants that each test one clear idea, fit the platform's fields, and make only claims the business can back up. The output is ready to paste into an ad tool, with every claim checked before it goes live.

## When to use

- Launching a campaign and needing several headline and body variants.
- Refreshing ads that have stopped performing, with new angles.
- Setting up a structured test of messages for one audience.

## When not to use

- Long-form landing pages, emails or brand strategy.
- Choosing targeting, budgets or bids. This skill covers the words.
- Regulated categories (health, medicines, financial products, gambling, alcohol, and similar) without a qualified reviewer. The skill can draft, but the copy must be reviewed before use.

## Inputs to ask for

Ask for anything missing. Character limits come from the user, from the platform's current documentation, because limits differ by platform and format and change over time.

1. Platform and ad format, and the fields to fill (headline, description, primary text, call to action).
2. Character limits for each field, and how many variants per field.
3. Product or service facts: what it is, who it is for, price and offer, and what makes it different.
4. Evidence behind each claim: test results, reviews the user can point to, certifications, guarantees and their conditions.
5. Audience: who they are and what they want or worry about.
6. The landing page's main message and call to action.
7. Brand voice, words to use and avoid, and any mandatory wording.
8. Country, language, and whether the category is regulated.

## Steps

1. **Build the fact sheet.** List each fact you will use and label it: substantiated (the user has evidence), needs evidence, or opinion. Only substantiated facts go into copy as factual claims. Opinion can appear only as clearly subjective wording, and never as a measurable claim ("fastest", "number one", "clinically proven").
2. **Choose three to five angles.** Make them genuinely different: the problem the buyer has, the outcome they get, a specific feature, the offer, an objection answered, or who it is for. Use social proof only if real and usable. Each variant tests one idea; keep the call to action and offer constant across variants unless the offer is the thing being tested.
3. **Write within limits.** For each angle, write the headlines and body text requested. Count characters including spaces and punctuation and show the count next to each line. If over, cut, do not abbreviate into nonsense. Note that some platforms count certain characters or emoji differently, so the user should confirm in the ad preview.
4. **Match the landing page.** The promise, price and call to action in the ad must match what the visitor sees after clicking.
5. **Run the claims checklist** from [ad-claims-checklist.md](ad-claims-checklist.md) against every variant. Mark each one pass, fix or needs review, and give the fix.
6. **Flag regulated and sensitive content.** If the category or the claims touch health, finance, employment, housing, credit, alcohol, gambling, children, politics or similar areas, mark the set "needs review" by someone who knows the platform's policy and local law for the country, and say why.
7. **Suggest how to test.** Pair variants so that one thing differs, ask which metric the user will judge by, and remind them to run tests long enough to compare fairly. Do not predict performance.
8. **Self-check.** Confirm every count is within the limit, every claim is on the fact sheet as substantiated, and nothing implies an endorsement, review or result the user did not provide.

## Output format

```markdown
**Fact sheet**
| Fact | Status: substantiated / needs evidence / opinion | Evidence |

**Variants** ([platform], [format])
Angle 1: [name]
- Headline: "..." ([n]/[limit])
- Body: "..." ([n]/[limit])
- Claims check: pass / fix: ... / needs review: ...

**Regulated or sensitive:** none / needs review because ...

**Test plan:** pairs, metric chosen by the user, what stays constant
```

## Example

**Input:** Search ad for a local bike repair workshop. Headlines limited to 30 characters, descriptions to 90 (supplied by the user). Facts: same-day repairs for punctures and brake adjustments if dropped off before noon; fixed-price service menu on the website; free collection within the town for services over a stated amount. No awards. Reviews exist but the user has not confirmed they can be quoted.

**Output (abridged):**

| Fact | Status | Evidence |
|---|---|---|
| Same-day puncture and brake repairs if in before noon | Substantiated, with condition | Workshop policy |
| Fixed-price service menu | Substantiated | Price list on site |
| Free collection in town | Substantiated, with condition | Minimum spend stated on site |
| "Best in town" | Opinion | Do not use |

Angle 1: speed

- Headline: "Same-day puncture repairs" (25/30)
- Body: "Drop off before noon for same-day puncture and brake repairs. Fixed prices online." (82/90)
- Claims check: pass, condition stated.

Angle 2: convenience

- Headline: "Free bike collection in town" (28/30)
- Body: "We collect and return your bike for services over [amount]. See prices online." (count once [amount] is filled)
- Claims check: fix, keep the minimum spend in the ad, not only on the site.

## Limits and safety

- Never invent features, prices, discounts, reviews, ratings, awards, endorsements or results. Use only facts the user supplies and can substantiate.
- Comparisons with competitors must be fair, current, like for like and verifiable. Rules on comparative and environmental claims, pricing displays and endorsements vary by country; the user must check local advertising rules.
- Regulated categories need review by a qualified person before publishing, and platforms have their own policies that may be stricter than the law.
- Do not write copy that targets or excludes people in ways that may be discriminatory, especially for jobs, housing and credit.
- Remind the user not to paste customer personal data, unreleased financial results or confidential plans into the assistant.
- This is copywriting help, not legal or regulatory advice, and it cannot predict how ads will perform.
