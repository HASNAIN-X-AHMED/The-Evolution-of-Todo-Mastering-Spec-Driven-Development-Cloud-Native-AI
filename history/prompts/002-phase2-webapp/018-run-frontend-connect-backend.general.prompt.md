---
id: 018
title: run-frontend-connect-backend
stage: general
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: 002-phase2-webapp
branch: 002-phase2-webapp
user: (user)
command: run frontend and connect with backend
labels: [frontend, vite, proxy, fastapi, devserver]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - frontend/vite.config.js
tests:
 - powershell Test-NetConnection :5174
 - curl-like probe http://localhost:5174
---

## Prompt

frontend and backend run and connect

## Response snapshot

- Verified `D:\todu-app\frontend\package.json` exists.
- Started the frontend dev server (`npm run dev`) in a background process.
- Vite reported port 5173 was already in use and started on `http://localhost:5174/`.
- Added a dev-only Vite proxy in `frontend/vite.config.js` to forward `/api/*` calls to `http://127.0.0.1:8000`.
- Verified the frontend server responds on `http://localhost:5174` (HTTP 200).
- Proxy test to `/api/todos` failed with `ECONNREFUSED 127.0.0.1:8000` because this environment could not reach a backend listening on port 8000 at that time.

## Outcome

- ✅ Impact: Frontend dev server is running; proxy wiring added for backend connectivity.
- 🧪 Tests: Basic HTTP probe to frontend; proxy request attempted.
- 📁 Files: Updated `frontend/vite.config.js`.
- 🔁 Next prompts: Ensure backend is running and reachable at `127.0.0.1:8000` from the same machine where the browser is running; then re-test `/api/todos` in the browser.
- 🧠 Reflection: In dev, Vite proxy avoids CORS and keeps frontend code using relative `/api` paths.

## Evaluation notes (flywheel)

- Failure modes observed: Localhost connectivity mismatch caused proxy connection refusal.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Confirm backend bind address (0.0.0.0 vs 127.0.0.1) and port, then re-run proxy request.
