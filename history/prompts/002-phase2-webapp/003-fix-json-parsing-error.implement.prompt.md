---
ID: 003
TITLE: Fix JSON Parsing Error and 500 Responses
STAGE: implement
DATE_ISO: 2026-01-09
SURFACE: agent
MODEL: claude-sonnet-4-5-20250929
FEATURE: 002-phase2-webapp
BRANCH: 002-phase2-webapp
USER: unknown
COMMAND: fix json parsing error
LABELS: ["fix", "backend", "frontend", "error-handling", "json"]
LINKS:
  SPEC: null
  TICKET: null
  ADR: null
  PR: null
FILES_YAML:
  - backend/main.py
  - backend/auth.py
  - frontend/src/app/page.tsx
  - frontend/src/app/login/page.tsx
  - frontend/src/app/signup/page.tsx
---

# PROMPT_TEXT
My project is failing with: "Unexpected token 'I', 'Internal Server Error' is not valid JSON". Fix this backend/frontend error completely.

# RESPONSE_TEXT
I implemented a global exception handler in the FastAPI backend to ensure all errors return valid JSON. On the frontend, I added a `safeJson` utility and error UI components to prevent crashes when the server returns 500 errors.

# OUTCOME
The application no longer crashes on backend exceptions. Frontend gracefully handles and displays error messages, and backend enforces JSON response standards.
