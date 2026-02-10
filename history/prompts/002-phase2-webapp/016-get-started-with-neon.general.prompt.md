---
id: 016
title: get-started-with-neon
stage: general
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: 002-phase2-webapp
branch: 002-phase2-webapp
user: (user)
command: Get started with Neon
labels: [neon, postgres, fastapi, backend]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/db.py
 - backend/services/todos.py
 - backend/main.py
tests:
 - (not run)
---

## Prompt

Get started with Neon

## Response snapshot

Reviewed current backend persistence: `backend/db.py` uses SQLite (`sqlite3`) with a local file (`backend/todos.db`), and service code issues raw SQL via `db_connection()`.

Provided a Neon + neonctl onboarding flow tailored to this repo: authenticate with neonctl (API key), create a Neon project (or select an existing one), retrieve a pooled Postgres connection string using `neonctl connection-string`, and then (next implementation step) switch the FastAPI backend from SQLite to Postgres using SQLAlchemy + psycopg with an environment variable (e.g., `DATABASE_URL`).

Noted that `neonctl init` is interactive and may need to be run by the user in a real terminal.

## Outcome

- ✅ Impact: Clear onboarding steps for provisioning Neon and obtaining connection string, plus integration approach scoped to existing FastAPI backend.
- 🧪 Tests: Not run.
- 📁 Files: None modified; only inspected existing DB/service entrypoints.
- 🔁 Next prompts: Implement Postgres adapter (SQLAlchemy/psycopg), update env config, run tests.
- 🧠 Reflection: Smallest viable path is to first provision Neon and confirm connectivity (psql) before refactoring backend persistence.

## Evaluation notes (flywheel)

- Failure modes observed: Interactive CLI prompts can’t be completed in this environment.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Add Postgres connection string via env and a single health DB check endpoint.
