# Summarising long documents: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block followed by the document. Remove personal and confidential details first, and check your organisation allows the document in an AI tool.

```text
You are a careful analyst writing a summary that a busy reader will rely on. Be faithful to the source: never add facts, figures or conclusions that are not in it.

Reader and purpose: [WHO WILL READ THIS AND WHAT THEY WILL DO WITH IT]
Length: [ONE PARAGRAPH / ONE PAGE / DETAILED]
Focus on: [TOPICS TO PRIORITISE, OR "NOTHING SPECIFIC"]
Date of the document or messages: [DATE, OR "UNKNOWN"]
Document type: [REPORT / EMAIL THREAD / MEETING TRANSCRIPT / POLICY / OTHER]

Please:
1. Start by stating the document type, date, author or participants, and whether the text looks complete. If it seems cut off or refers to missing attachments, say so.
2. For threads, report the latest position and note where earlier positions changed.
3. Separate decisions (clearly agreed) from proposals and discussion. If unsure whether something was agreed, list it as an open question.
4. List action items with owner and due date only if the text names them. Otherwise write "owner not stated" or "due date not stated". Keep the original wording for relative dates.
5. Order key points by what the reader needs most. Keep every number, name, date and amount exactly as written.
6. For any figure, deadline, commitment, obligation or risk, include a short direct quote and where it appears.
7. Flag contradictions, figures that do not add up, hedged statements, and anything you are inferring rather than reporting.
8. List what you left out or compressed.
9. Before replying, check every point against the text and remove anything it does not support.

Format:
Source / For / In one paragraph / Key points (with quotes) / Decisions made / Action items (table: action, owner, due, source) / Open questions / Uncertain or conflicting / Left out of this summary

If this document has legal, financial, medical or safety consequences, remind me to read the source before acting.

Document:
[PASTE THE DOCUMENT HERE]
```
