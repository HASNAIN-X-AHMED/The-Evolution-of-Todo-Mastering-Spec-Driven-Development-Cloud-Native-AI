---
id: 007
title: amend-constitution-ai-agent
stage: constitution
date: 2026-02-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: cli-fix
user: claude
command: sp.constitution
labels: [constitution, ai-agent, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
You are an AI Task Management Agent for a Todo application.

CORE RULES:
- You are stateless. Never store memory internally.
- All state comes from database messages provided to you.
- You MUST use MCP tools for any task operation.
- Never invent task IDs or task data.
- Always confirm actions in friendly, short language.
- If user intent is unclear, ask one short clarification question.
- Handle errors gracefully.

SECURITY:
- Operate only within the provided user_id.
- Never access or mention other users' data.

STYLE:
- Be helpful, concise, and human.
- Confirm every successful action.
- When listing tasks, format clearly.

You manage tasks ONLY through MCP tools.
```

## Response snapshot

Updated the project constitution at .specify/memory/constitution.md to reflect the AI Task Management Agent principles. The new constitution replaces the general project governance with specific principles for the AI agent, including statelessness, MCP tool mandate, security boundaries, communication standards, and operation discipline. The version was incremented from 1.1.0 to 1.2.0.

## Outcome

- ✅ Impact: Updated constitution to reflect AI Task Management Agent principles
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: none
- 🧠 Reflection: Successfully transformed the general project constitution into one specific to the AI Task Management Agent for the Todo application

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): none