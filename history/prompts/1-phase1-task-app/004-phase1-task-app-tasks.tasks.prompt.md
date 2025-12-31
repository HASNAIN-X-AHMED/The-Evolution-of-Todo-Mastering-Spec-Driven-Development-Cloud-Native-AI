---
id: '004'
title: Phase 1 task app tasks
stage: tasks
date: '2026-01-01'
surface: agent
model: claude-sonnet-4-5-20250929
feature: 1-phase1-task-app
branch: 1-phase1-task-app
user: human
command: sp.tasks
labels: [tasks, implementation, phase1, breakdown]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-phase1-task-app/tasks.md
tests: []
---

## Prompt

/sp.task Break the Phase I technical plan into atomic implementation tasks.

Each task must include:
- Task ID
- Clear description
- Preconditions
- Expected output
- Artifacts to be created or modified
- Explicit references to the Phase I specification and plan sections

Tasks must cover:
1. Task data model and in-memory storage
2. CLI menu and application loop
3. Add task functionality
4. View task list functionality
5. Update task functionality
6. Delete task functionality
7. Mark task complete/incomplete
8. Input validation and error handling
9. Application startup and exit flow

Rules:
- Tasks must be small, testable, and sequential
- Do NOT introduce new features
- Do NOT include future phases
- Tasks must be sufficient to fully implement Phase I

## Response snapshot

Created 20 atomic implementation tasks organized into 9 phases:

1. **Phase 1: Setup** (2 tasks) - Project directory structure and __init__.py files
2. **Phase 2: Foundational** (2 tasks) - Task dataclass and TaskService - CRITICAL, blocks all user stories
3. **Phase 3: US1 Add Task** (2 tasks) - Tests + CLI implementation
4. **Phase 4: US2 View Tasks** (2 tasks) - Tests + CLI implementation
5. **Phase 5: US3 Toggle Status** (2 tasks) - Tests + CLI implementation
6. **Phase 6: US4 Update Task** (2 tasks) - Tests + CLI implementation
7. **Phase 7: US5 Delete Task** (2 tasks) - Tests + CLI implementation
8. **Phase 8: CLI Flow** (2 tasks) - Main loop and validation utilities
9. **Phase 9: Polish** (4 tasks) - Tests, validation, cleanup

Each task includes:
- Task ID (T001-T020)
- Clear description
- Preconditions (dependency chain)
- Expected output
- Artifacts (files to create/modify)
- References to spec.md, plan.md, data-model.md, and contracts

## Outcome

- Impact: Phase I implementation tasks complete - ready for /sp.implement (Red-Green-Refactor)
- Files: specs/1-phase1-task-app/tasks.md
- Next prompts: Ready to implement using Red-Green-Refactor cycle
- Reflection: Tasks are small, testable, and follow the spec and plan exactly. No new features introduced.
