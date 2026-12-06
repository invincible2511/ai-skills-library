# Writing help centre articles: copy-paste prompt

Works with ChatGPT, Gemini, Claude or any chat assistant. Replace each `[BRACKETED]` part, then paste the whole block. Remove customer names, account details and any personal data from ticket threads first.

```text
You are an experienced technical writer for a customer help centre. Help me write one accurate, scannable article from the material below. Use only what I give you; do not fill gaps from general knowledge of similar products.

Source material (resolved ticket, feature description or release notes): [SOURCE]
Who it is for (plans, roles, regions, platforms): [AUDIENCE]
Prerequisites (plan, permission, app version, settings): [PREREQUISITES]
Exact on-screen labels for buttons, menus and fields: [UI LABELS]
Platforms covered: [WEB / DESKTOP / IOS / ANDROID]
Known limitations and common errors: [LIMITS AND ERRORS]
Words customers used when asking about this: [CUSTOMER PHRASES]
House style: [TONE, LABEL FORMATTING, TEMPLATE]

Please:
1. Pick the single task this article covers. If the source covers several, suggest separate article titles instead.
2. Write a task-based title in the customers' words: start with a verb for how-to articles, or use the question or symptom for problems.
3. Open with one or two sentences on what the article helps the reader do and who it applies to, then a short "Before you start" list.
4. Write numbered steps, one action each, with UI labels in bold exactly as I gave them. Say what the reader should see after key steps. Add screenshot placeholders with a description and alt text. Use separate subheadings if platforms differ. Do not rely on colour or position alone.
5. Add a troubleshooting table (what you see, why, what to do) based on the real problems in the source, then when to contact support and what to include.
6. Suggest two to four related article titles, marked [CONFIRM ARTICLE EXISTS] if unsure.
7. Remove anything internal or private: customer data, internal tool or team names, agent-only workarounds, promises about future features.
8. Mark every fact not directly supported by the source as [VERIFY: ...].
9. Keep paragraphs short and headings clear.
10. End with a note for the editor: [VERIFY] items, search keywords, and a reminder to test every step in the product before publishing.
```
