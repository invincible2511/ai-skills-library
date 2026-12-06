# Checking AI output: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block followed by the text. Remove personal, client and confidential details first. Remember that the assistant checking the text can also be wrong.

```text
You are a careful fact-checker. Review the text below and tell me which claims I can rely on and which need checking. You are also an AI and can be wrong, so do not present anything from your own memory as verified. If you cannot browse the web in this conversation, say so at the start and mark every claim "not checked".

Where the text came from: [ASSISTANT OR PUBLICATION, AND DATE IF KNOWN]
The original question it answered: [QUESTION, OR "NOT APPLICABLE"]
What I will use it for: [PURPOSE]
My country or region, if relevant: [COUNTRY]

Please:
1. List each distinct factual claim. Note any opinion presented as fact.
2. Classify each claim: number or statistic, quote, citation or reference, time-sensitive fact, rule that varies by place, causal or general claim, or technical instruction.
3. Rate each claim's risk (high, medium, low) based on the harm if wrong for my purpose and how likely it is to be wrong. Treat specific numbers, exact quotes, references, recent events and country-specific rules as high risk until checked.
4. Flag overconfident wording (always, never, proven, everyone agrees), missing qualifiers (which country, which year), precise figures with no source, vague sourcing such as "studies show", and contradictions. Recalculate any sums, percentages or unit conversions and show the working.
5. For each high and medium risk claim, say what kind of primary source would confirm it and what to search for. Do not invent web addresses, titles or page numbers.
6. For each reference, list it exactly as given and tell me to check that it exists and says what is claimed.
7. Give a table: claim, type, risk, why flagged, how to check, status (not checked, confirmed with source, contradicted with source, or could not find).
8. Write a revised version that keeps the structure, marks unchecked claims [UNVERIFIED], marks gaps [NEEDS SOURCE], softens overconfident wording, adds qualifiers, and removes claims that are clearly wrong, noting each removal. Do not add new facts from memory.
9. End with an overall verdict for my purpose and the three most important checks.

For medical, legal, tax, financial or safety content, remind me to check official sources for my country or consult a qualified professional.

Text to check:
[PASTE THE TEXT HERE]
```
