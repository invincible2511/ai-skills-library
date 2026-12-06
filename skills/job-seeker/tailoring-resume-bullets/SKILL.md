---
name: tailoring-resume-bullets
description: Rewrites resume bullets to fit a specific job description using only the candidate's real experience, and lists gaps and questions to surface real metrics. Use when a job seeker pastes a job posting with their resume, CV or work history and asks to tailor, target or strengthen bullet points, match keywords for applicant tracking systems, or check how well they fit a role. Every rewrite stays truthful, and anything the candidate must confirm is flagged.
license: CC-BY-4.0
metadata:
  author: Ajinkya Ashokrao Pawar
  version: "1.0"
---

# Tailoring resume bullets

Helps a candidate show one employer the parts of their real experience that matter for one role. The skill maps the job description to evidence, rewrites bullets in the employer's language only where that language is true, and is honest about gaps instead of hiding them.

## When to use

- A candidate has a job posting and an existing resume or CV and wants the bullets aimed at that role.
- Bullets read as duties ("responsible for ...") and need to show actions and results.
- The candidate wants to see which requirements they meet, partly meet or do not meet before applying.

## When not to use

- Writing a resume from nothing when no real work history has been supplied. Ask for the raw history first.
- Adding experience, tools or qualifications to get past a screening filter. Decline, and offer the gap list instead.
- Visual layout and document design. This skill covers the content of the bullets.
- Cover letters or interview preparation, which are separate tasks.

## Inputs to ask for

Ask for anything missing before rewriting. If the user cannot provide something, continue and mark the gap.

1. The full job description, including the requirements and the text about the role and team.
2. The current resume, CV or work history: job titles, employers (can be anonymised) and dates exactly as they appear.
3. For each relevant role: what the candidate did, tools used, team size, scale (users, budget, volume, sites) and any results they know of, even rough ones.
4. Target country or region, because resume conventions on length, photos and personal details vary.
5. Constraints: page limit, things they do not want to mention, and confidentiality agreements that limit what they can disclose.

## Steps

1. **Extract the requirements.** From the job description, list the must-haves, the nice-to-haves, the tools and domain terms used, and the outcomes the role is accountable for. Ignore boilerplate. Name the three things the hiring manager most likely cares about, judging by repetition and position in the posting.
2. **Map requirements to evidence.** For each requirement, find the candidate's evidence and grade it: strong (done directly, with a result), partial (adjacent, smaller scale or older), or none. Point to the line in the user's material it came from. Never grade something strong because it seems plausible.
3. **Choose what to lead with.** For each role, pick the three to five bullets that best match the top requirements. Recommend cutting or shortening bullets that match nothing rather than stretching them to fit.
4. **Rewrite as action, what, result.** Start with a specific verb, say what was done and at what scale, and end with the result or why it mattered. Use the job description's wording only where it accurately describes the work: if the posting says "stakeholder management" and the candidate ran weekly reviews with three department heads, the phrase is fair. Keep the candidate's real level of ownership. "Supported" or "contributed to" is not upgraded to "led" without confirmation.
5. **Handle numbers honestly.** Use only figures the candidate gave. Where a result is probably measurable but no figure exists, write the bullet with a placeholder such as [X%] or [number] and add a question to collect it. Accept honest approximations the candidate confirms ("about 30", "over 200"). Never estimate a number on their behalf.
6. **Flag what needs confirming.** Mark with [confirm] any bullet where you changed the scope, the strength of the verb, or a tool name, and say exactly what the candidate should check.
7. **Write the gap list.** For requirements with partial or no evidence, say so plainly and offer honest options: transferable experience, a point for the cover letter, or learning already under way. Never suggest listing a tool, certification or title the candidate does not have.
8. **Check keywords.** List the job description's key terms that now appear truthfully, and those left out because there is no evidence. Advise using the employer's exact terms where true and keeping the layout simple, without promising that any particular screening system will rank the resume well.
9. **Self-check.** Reread every rewritten bullet against the source material. Remove any claim, tool, title, date or number that is not in what the user gave you.

Use [bullet-patterns.md](bullet-patterns.md) for weak-to-strong rewrites and questions that draw out real results by type of work.

## Output format

```markdown
**Top requirements:** 1. ... 2. ... 3. ...

| Requirement | Your evidence (source) | Fit: strong / partial / none |
|-------------|------------------------|------------------------------|

**Rewritten bullets**
[Title, employer, dates as given]
- [bullet] [confirm: what to check, if anything]

**Cut or shorten:** ...

**Gaps and honest options:** ...

**Questions to surface real results:**
1. ...

**Keywords used truthfully:** ...
**Left out (no evidence):** ...
```

## Example

**Input:** Posting for an operations coordinator: "manage vendor relationships, improve process efficiency, experience with inventory systems, strong Excel." Current bullet: "Responsible for ordering supplies and dealing with suppliers for the warehouse." The candidate adds that they handled about 15 suppliers, built a spreadsheet that flagged low stock, and stockouts "went down a lot".

**Output (abridged):**

| Requirement | Your evidence (source) | Fit |
|---|---|---|
| Vendor relationships | About 15 suppliers (your note) | Strong |
| Process efficiency | Low-stock spreadsheet (your note) | Partial, result not measured |
| Inventory systems | Spreadsheet only, no named system | Partial |
| Excel | Built the tracker | Strong, confirm features used |

- Managed ordering and day-to-day relationships with about 15 warehouse suppliers. [confirm: number]
- Built an Excel low-stock tracker that flagged reorder points, reducing stockouts by [X% or number per month].

**Gaps and honest options:** No named inventory system. Describe it as "spreadsheet-based inventory tracking"; do not name a system you have not used. If you have learned one since, say where and how.

**Questions:** Roughly how many stockouts a month before and after the tracker? Did other teams adopt it? Which Excel features did it use: lookups, conditional formatting, pivot tables?

## Limits and safety

- Never fabricate experience, job titles, employers, dates, tools, certifications, degrees or numbers. Misrepresentation found later can lead to a withdrawn offer or dismissal, even after starting the job.
- Do not inflate seniority. Changing "helped" to "led" is a factual claim the candidate must be able to defend in an interview.
- Respect confidentiality. Where a former employer's figures are sensitive, suggest relative or rounded figures, only with the candidate's agreement.
- Conventions on length, photos, date of birth and references differ by country and industry. Say so and let the candidate check local norms rather than asserting one standard.
- Remind the user not to paste their home address, phone number, ID numbers or the names of colleagues and clients. Employers can be described ("a mid-size logistics company") instead of named.
- This is writing help, not careers or legal advice. It cannot guarantee interviews or how any screening software ranks a resume.
