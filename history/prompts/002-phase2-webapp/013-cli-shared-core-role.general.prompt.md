---
id: 013
title: cli-shared-core-role
stage: general
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: 002-phase2-webapp
branch: 002-phase2-webapp
user: (user)
command: (conversation)
labels: [cli, phase1, shared-core]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - (none)
tests:
 -
---

## Prompt

You are the CLI agent for the "todu-app" project.

Context:
- Existing CLI lives in todo_app/main.py
- CLI is fully working, in-memory, Phase I
- Tests already pass (69/69)
- Backend (FastAPI) is being added in backend/
- Goal: CLI should remain fully functional, but understand the new backend structure

Tasks:

1. Understand that the CLI should:
   - Continue running in-memory
   - Use a shared core module for all business logic
   - Not directly access SQLite or backend DB
   - Provide same UX and commands as Phase I

2. Understand the shared core module:
   - Folder: todo_app/core/
   - Contains:
     - services.py → CRUD functions
     - models.py → Todo data models
   - CLI should use these functions instead of inline logic
   - Backend will also use these functions for business rules

3. CLI behavior to preserve:
   - List todos
   - Add todo
   - Edit todo
   - Delete todo
   - Exit
   - Input/output remains identical

4. Integration rules:
   - CLI calls shared core only
   - Backend uses shared core + SQLite for persistence
   - CLI should NOT break if backend folder or DB exists
   - Any future enhancements to backend should not affect CLI

5. Safety:
   - Do not modify CLI flow
   - Do not delete any existing CLI code
   - Only refactor business logic into shared core if necessary
   - Ensure CLI runs with:
     python -m todo_app.main
   - Ensure all tests still pass

6. Expected output from you (the CLI agent):
   - Acknowledge understanding of backend + core + shared services
   - Ready to call shared services for all todo operations
   - Maintain 100% error-free Phase I behavior

Instruction:
- CLI, confirm that you understand your role with the new backend and shared core module.
- Do not execute backend code; just understand and route all todo logic to shared core.

## Response snapshot

Confirmed understanding:
- Phase I CLI remains the authoritative interactive UX and stays strictly in-memory.
- CLI must not access backend/SQLite; it should depend only on a shared core module for business rules.
- Backend will be added under `backend/` and will also call the shared core, but with SQLite persistence.
- CLI must remain runnable via `python -m todo_app.main`, and existing tests must keep passing unchanged.
- Any refactor to introduce `todo_app/core/{models.py,services.py}` must be done in a way that preserves the current CLI flow, output strings, and test-coupled public APIs.

## Outcome

- ✅ Impact: Clear division of responsibilities established (CLI=in-memory UX; backend=HTTP+SQLite; shared core=business rules).
- 🧪 Tests: Not run (no code changes).
- 📁 Files: None changed.
- 🔁 Next prompts: Proceed with Task 1 (FastAPI backend) while keeping CLI untouched.
- 🧠 Reflection: The test suite tightly couples to `todo_app` module APIs, so any shared-core refactor must be additive and backwards-compatible.

## Evaluation notes (flywheel)

- Failure modes observed: Risk of breaking CLI/test behavior if shared-core refactor changes public signatures or CLI output.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Add shared core as a thin internal layer and adapt existing `TaskService` without changing its public API.
