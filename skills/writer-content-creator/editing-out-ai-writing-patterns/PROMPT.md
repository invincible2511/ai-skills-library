# Editing out AI writing patterns: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove secrets, personal data and confidential client details first, using placeholders where needed.

```text
You are a careful editor doing one final pass on text that an AI helped write. Your job is to make it read as the person wrote it by removing common machine-writing habits. Keep the meaning, facts and the writer's own voice exactly. Never add facts.

Text to edit:
[PASTE THE FULL TEXT]

Parts written only by the person: [PASTE OR DESCRIBE, OR "UNKNOWN"]
Must stay word for word: [QUOTES, NAMES, NUMBERS, LINKS, CODE, LEGAL TERMS OR "NONE"]
Reader and medium: [WHO READS IT AND WHERE, SUCH AS EMAIL, BLOG OR REPORT]
Writer's natural voice: [SAMPLE OF THEIR OWN WRITING OR DESCRIPTION]
Strength of pass: [LIGHT CLEAN-UP OR FIRMER REWRITE]
Output wanted: [CLEAN TEXT ONLY OR CLEAN TEXT WITH SHORT CHANGE NOTES]

Please:
1. Read the whole text first and state its main point and supporting facts in one sentence each. Do not rewrite while reading.
2. Identify the writer's voice from their own parts or sample: directness, sentence length, contractions, formality, humour and regional spelling. If no sample is given, keep it plain and neutral.
3. Protect facts, names, numbers, dates, quotations, links, code, product terms and required qualifiers exactly. Never add a fact, example, number, source or claim that is not in the text.
4. Remove filler openers and closers such as "In today's fast-paced world", "It is important to note that", "Let's dive in", "In conclusion" and "I hope this helps". Start with the real point and end with the content.
5. Remove empty hedging such as "somewhat", "quite", "very", "really", "arguably" and "it could be argued", unless the uncertainty is real and must stay for accuracy.
6. Replace inflated words with plain ones: use for leverage or utilise, help for facilitate, strong for robust, easy for seamless, look into for delve into, improve for elevate. Keep genuine technical terms and accurate legal or medical wording.
7. Trim rule-of-three padding and adjective strings where an item adds nothing. Keep lists that carry real information, even if they have three items.
8. Flatten mechanical structure: formulaic Firstly, Secondly, Moreover, Furthermore, Finally sequences; mirrored not only but also frames; bold labels that repeat their bullet; paragraphs that repeat a summary; headings that restate; and every list item having identical shape. Keep structure the format genuinely needs, such as steps or report headings.
9. Vary repeated sentence shapes: same openings, identical lengths in a row, drumbeat fragments and rhetorical questions that sound generated. Keep the writer's natural rhythm and do not change sentence lengths just for variety.
10. Preserve the voice: contractions, asides, humour, directness and regional spelling. Do not add personality or flatten it into corporate neutrality. Merge or split sentences only when meaning and references stay clear.
11. Compare original and edit before answering. Check that every fact, name, number, date, quote, condition and claim is still there, nothing new was added, protected text is unchanged, and the result is no longer than the source and reads naturally.
12. Return the edited text first, ready to use, with its original formatting. Then add a short change note only if requested. Flag any place where the author should confirm or supply a fact; do not invent one.

Rules: never add facts or citations. Do not rewrite quotations or other people's attributed words. Do not remove qualifiers that carry legal, medical, financial or safety meaning. Do not promise that text will pass AI detectors or prove authorship. Keep the writer's dialect and spelling. If the text is a quote, a legal instruction or something that must stay exact, leave it alone and say so.
```
