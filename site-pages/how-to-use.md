---
title: How to use AI skills with Claude, ChatGPT and Gemini
description: Install the skills as Agent Skills in claude.ai, Claude Code or the Claude API, or paste the prompt versions into ChatGPT, Gemini or any assistant.
---

# How to use these skills

Each skill lives in its own folder:

```text
skills/<role>/<skill-name>/
  SKILL.md     the Agent Skill: front matter plus instructions
  PROMPT.md    the same skill as one copy-paste prompt
  *.md         optional templates or checklists the skill refers to
```

## With Claude: Agent Skills

Agent Skills are folders of instructions that Claude loads only when they are relevant. At start-up Claude sees each skill's name and description; when your request matches, it reads the full `SKILL.md`.

### Claude Code

Copy a skill folder into your personal skills directory, or into a project's `.claude/skills/` directory to share it with everyone working on that project:

```bash
git clone https://github.com/invincible2511/ai-skills-library.git
mkdir -p ~/.claude/skills
cp -r ai-skills-library/skills/software-developer/reviewing-code-changes ~/.claude/skills/
```

Then ask for the task in your own words ("review this diff before I merge it").

### claude.ai and the Claude apps

Skills can be added on plans where Skills are available, with code execution turned on: in Claude, open Customize, then Skills, then Add, then Upload skill, and switch the skill on. Every skill page has a ready-made zip to download; see [pick your skills](pick.md#claude-ai) for the steps. To make the zip yourself, zip the skill folder so that the folder itself is at the top of the archive:

```bash
cd ai-skills-library/skills/teacher
zip -r planning-differentiated-lessons.zip planning-differentiated-lessons
```

### Claude API

The Claude API supports uploading custom skills and attaching them to requests through the code execution tool. See Anthropic's documentation on Agent Skills for the current endpoints and beta headers, then upload the skill folder as it is.

## With ChatGPT, Gemini or any other assistant

Open the skill's `PROMPT.md` (or the "Copy-paste prompt" section at the bottom of each skill page on this site), copy the block, replace each `[BRACKETED]` placeholder, delete lines that do not apply, and paste it into a new chat. If you use one prompt often, save it as a custom instruction, a custom GPT, a Gem, or a project prompt, depending on the tool.

## Getting good results

- **Give the inputs the skill asks for.** The quality of the output depends on the facts you supply. Missing facts stay as placeholders rather than being invented.
- **Answer the assistant's questions.** Several skills ask two or three clarifying questions before producing anything.
- **Check the output.** Treat it as a first draft from a capable colleague who has never seen your situation.
- **Keep private data out.** Anonymise names, contact details, account numbers and anything about health, unless your organisation has approved the tool for that data.
