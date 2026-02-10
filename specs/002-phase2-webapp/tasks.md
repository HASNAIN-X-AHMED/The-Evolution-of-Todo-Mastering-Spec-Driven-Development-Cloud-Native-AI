# Tasks: 002-phase2-webapp (Phase II Full-Stack Todo Application)

**Input**: Design documents from `/specs/002-phase2-webapp/`
**Prerequisites**: `plan.md` (required), `spec.md` (required)

**Tests**: Tests are OPTIONAL; Phase II spec does not mandate TDD, so tasks focus on implementation and manual/CLI verification steps.

**Organization**: Tasks are grouped by user story (US1–US7) to enable incremental delivery.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Establish repo structure and tooling for a two-project web app (Python API + Next.js frontend).

- [ ] T001 Create top-level folders `backend/` and `frontend/` and update repo README/notes if needed (paths: `backend/`, `frontend/`)
  - Preconditions: Phase II spec exists (`specs/002-phase2-webapp/spec.md`).
  - Expected outcome: A clean separation of Python REST API and Next.js app.
  - Artifacts: Create directories `backend/`, `frontend/`.
  - References: Spec “Non-Functional Constraints” (FR-040..FR-045) and Constitution “Phase II: Full-Stack Web Application” (.specify/memory/constitution.md:90-111).

- [ ] T002 Initialize Python backend project skeleton for REST API (paths: `backend/pyproject.toml`, `backend/src/`, `backend/tests/`)
  - Preconditions: T001 complete.
  - Expected outcome: Python project can run a web server locally.
  - Artifacts: `backend/pyproject.toml`, `backend/src/`, `backend/tests/`.
  - References: Spec “API Endpoint Definitions” and “Functional Requirements” (FR-010..FR-018), Constitution “Backend: Python 3.11+… REST API”.

- [ ] T003 Initialize Next.js (TypeScript) frontend using App Router (paths: `frontend/package.json`, `frontend/app/`)
  - Preconditions: T001 complete.
  - Expected outcome: Next.js dev server runs and renders a home route.
  - Artifacts: `frontend/package.json`, `frontend/tsconfig.json`, `frontend/app/`.
  - References: Spec FR-024..FR-033, Constitution “Frontend: Next.js with TypeScript” (.specify/memory/constitution.md:98-101).

- [ ] T004 Add shared environment variable templates and local dev notes (paths: `backend/.env.example`, `frontend/.env.example`)
  - Preconditions: T002–T003 complete.
  - Expected outcome: Developers know what env vars are required for Neon + auth + proxying.
  - Artifacts: `backend/.env.example`, `frontend/.env.example`.
  - References: Spec FR-018, FR-037; Integration “Local development setup” (user request).

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story work.

- [ ] T005 Configure Neon PostgreSQL connection in backend (paths: `backend/src/todo_app/db.py` or equivalent)
  - Preconditions: T002, T004 complete; Neon connection string available.
  - Expected outcome: Backend can connect to Neon; connection errors are handled.
  - Artifacts: DB connection module, env var wiring.
  - References: Spec FR-018..FR-023; Constitution “Neon Serverless PostgreSQL”.

- [ ] T006 Set up migrations / schema management for PostgreSQL (paths: `backend/alembic/`, `backend/alembic.ini`)
  - Preconditions: T005 complete.
  - Expected outcome: DB schema can be created/updated reproducibly.
  - Artifacts: migration tooling config + initial migration.
  - References: Constitution “Database migrations managed via Alembic” (.specify/memory/constitution.md:151-154).

- [ ] T007 Define persistent data models for User and Todo (paths: `backend/src/todo_app/models/user.py`, `backend/src/todo_app/models/todo.py`)
  - Preconditions: T005–T006 complete.
  - Expected outcome: Database tables represent users + todos with required fields and relationships.
  - Artifacts: Model definitions + migration updates.
  - References: Spec “Key Entities” (User Account, Todo Item) and FR-019..FR-022.

- [ ] T008 Implement backend API routing structure and error response format (paths: `backend/src/todo_app/api/main.py`, `backend/src/todo_app/api/errors.py`)
  - Preconditions: T002 complete.
  - Expected outcome: API has consistent routing and consistent JSON error responses (no stack traces).
  - Artifacts: API app entrypoint, router modules, error handlers.
  - References: Spec FR-031, FR-039; user request “API routing and controller structure”.

- [ ] T009 Implement auth verification middleware for protected routes using Bearer JWT (HS256) (paths: `backend/src/todo_app/api/auth.py`)
  - Preconditions: T008 complete; shared `AUTH_JWT_SECRET` agreed.
  - Expected outcome: Requests to `/api/todos*` require valid token and produce 401 otherwise.
  - Artifacts: Middleware/dependency, token parsing + validation, user identity extraction.
  - References: Spec FR-007..FR-008; API section “All endpoints except authentication endpoints require auth”.

- [ ] T010 Add Next.js backend proxy for `/api/todos/*` to Python API (paths: `frontend/next.config.js` or middleware/route handler)
  - Preconditions: T003–T004 complete; Python API base URL known (local).
  - Expected outcome: Browser uses same-origin `/api/todos/*`; Next.js forwards to Python.
  - Artifacts: Next.js rewrite/proxy config.
  - References: User integration decision “Frontend proxies to Python”; Spec “Frontend communicates with backend via REST APIs” (FR-033).

## Phase 3: User Story 1 - User Account Creation (Priority: P1) 🎯 MVP

**Goal**: A new user can sign up with email/password and is signed in.

**Independent Test**: Visit `/signup`, create account, then redirected to `/todos` and appears authenticated.

- [ ] T011 [US1] Integrate Better Auth in Next.js and expose `POST /api/auth/signup` (paths: `frontend/app/api/auth/[...]/route.ts` or Better Auth handler)
  - Preconditions: T003–T004 complete.
  - Expected outcome: Signup endpoint creates user and returns/sets auth state.
  - Artifacts: Next.js auth route(s), Better Auth config, env vars.
  - References: Spec FR-001..FR-003 and endpoint `POST /api/auth/signup`.

- [ ] T012 [US1] Build Signup page UI with validation and redirect (paths: `frontend/app/(auth)/signup/page.tsx`)
  - Preconditions: T011 complete.
  - Expected outcome: UI shows validation errors; success redirects to `/todos`.
  - Artifacts: Signup page + reusable form components.
  - References: Acceptance scenarios under User Story 1; Spec FR-024, FR-035.

## Phase 4: User Story 2 - User Sign In (Priority: P1)

**Goal**: An existing user can sign in and stays signed in on refresh.

**Independent Test**: Visit `/signin`, sign in, refresh page, remain authenticated; redirect unauthenticated users away from `/todos`.

- [ ] T013 [US2] Expose `POST /api/auth/signin` and `POST /api/auth/signout` via Better Auth (paths: `frontend/app/api/auth/...`)
  - Preconditions: T011 complete.
  - Expected outcome: Signin works and signout clears session/token on client.
  - Artifacts: Auth routes/config updates.
  - References: Spec endpoints `/api/auth/signin`, `/api/auth/signout`; FR-004..FR-006.

- [ ] T014 [US2] Build Signin page UI + error messaging (paths: `frontend/app/(auth)/signin/page.tsx`)
  - Preconditions: T013 complete.
  - Expected outcome: Incorrect credentials show generic error; success redirects to `/todos`.
  - Artifacts: Signin page.
  - References: Acceptance scenarios under User Story 2; Spec FR-025, FR-034.

- [ ] T015 [US2] Implement frontend auth state handling + route protection (paths: `frontend/middleware.ts`, `frontend/app/(app)/todos/page.tsx`)
  - Preconditions: T013 complete.
  - Expected outcome: Unauthenticated users are redirected to `/signin`; session persists across navigation/refresh.
  - Artifacts: Middleware/guards, auth client wrapper.
  - References: Spec FR-005, FR-033; User Story 3 scenario #5.

## Phase 5: User Story 3 - View All Todos (Priority: P1)

**Goal**: Signed-in user sees only their todos.

**Independent Test**: Create todos for User A and User B; each sees only their own list.

- [ ] T016 [US3] Implement `GET /api/todos` in Python API with user scoping (paths: `backend/src/todo_app/api/todos.py`)
  - Preconditions: T007–T009 complete.
  - Expected outcome: Returns only authenticated user’s todos sorted by most recent.
  - Artifacts: Todos router + service/query.
  - References: Spec endpoint `GET /api/todos`; FR-012, FR-021..FR-022.

- [ ] T017 [US3] Build Todos list page with empty state and visual distinction (paths: `frontend/app/(app)/todos/page.tsx`, `frontend/app/(app)/todos/components/TodoList.tsx`)
  - Preconditions: T015–T016 complete.
  - Expected outcome: List renders; empty state shown; completed vs incomplete styled.
  - Artifacts: Page + components.
  - References: Spec FR-026, FR-030, FR-038; User Story 3 scenarios.

## Phase 6: User Story 4 - Create a Todo (Priority: P2)

**Goal**: Signed-in user can create a todo with title and optional description.

**Independent Test**: Submit form with title-only and with description; newest appears at top and incomplete by default.

- [ ] T018 [US4] Implement `POST /api/todos` with validation (paths: `backend/src/todo_app/api/todos.py`)
  - Preconditions: T016 complete.
  - Expected outcome: Creates todo for current user; rejects empty title.
  - Artifacts: Endpoint handler + validation + DB insert.
  - References: Spec endpoint `POST /api/todos`; FR-010..FR-011, FR-017.

- [ ] T019 [US4] Add todo creation UI (paths: `frontend/app/(app)/todos/components/TodoCreateForm.tsx`)
  - Preconditions: T017–T018 complete.
  - Expected outcome: User can add todo; list refreshes; validation errors displayed.
  - Artifacts: Component + client fetch wrapper.
  - References: Spec FR-027, FR-035.

## Phase 7: User Story 5 - Edit a Todo (Priority: P2)

**Goal**: Signed-in user can edit title/description of their todo.

**Independent Test**: Edit, save, observe updates; cannot edit other user’s todo.

- [ ] T020 [US5] Implement `PUT /api/todos/{id}` with ownership enforcement (paths: `backend/src/todo_app/api/todos.py`)
  - Preconditions: T018 complete.
  - Expected outcome: Updates only if todo belongs to current user; otherwise 404/403 per design.
  - Artifacts: Update handler + DB update query.
  - References: Spec endpoint `PUT /api/todos/{id}`; FR-014, FR-008.

- [ ] T021 [US5] Add edit UI (inline or modal) with cancel behavior (paths: `frontend/app/(app)/todos/components/TodoItem.tsx`)
  - Preconditions: T020 complete.
  - Expected outcome: User can edit and cancel; empty title shows validation error.
  - Artifacts: Component updates.
  - References: Spec FR-028; User Story 5 scenarios.

## Phase 8: User Story 6 - Delete a Todo (Priority: P3)

**Goal**: Signed-in user can delete their todo with confirmation.

**Independent Test**: Delete a todo, refresh, ensure it’s gone; cannot delete other user’s todo.

- [ ] T022 [US6] Implement `DELETE /api/todos/{id}` with ownership enforcement (paths: `backend/src/todo_app/api/todos.py`)
  - Preconditions: T020 complete.
  - Expected outcome: Todo removed for owner; unauthorized attempts blocked.
  - Artifacts: Delete handler.
  - References: Spec endpoint `DELETE /api/todos/{id}`; FR-015, FR-008.

- [ ] T023 [US6] Add delete UI with confirmation and feedback (paths: `frontend/app/(app)/todos/components/TodoItem.tsx`)
  - Preconditions: T022 complete.
  - Expected outcome: Confirm dialog; success feedback; list updates.
  - Artifacts: Component updates.
  - References: Spec FR-029; User Story 6 scenarios.

## Phase 9: User Story 7 - Mark Todo Complete/Incomplete (Priority: P2)

**Goal**: Signed-in user can toggle completion state.

**Independent Test**: Toggle complete/incomplete; refresh persists; cannot toggle others’ todos.

- [ ] T024 [US7] Implement `PATCH /api/todos/{id}/complete` and `/incomplete` with ownership enforcement (paths: `backend/src/todo_app/api/todos.py`)
  - Preconditions: T020 complete.
  - Expected outcome: Completion status toggles and persists.
  - Artifacts: Patch handlers.
  - References: Spec endpoints `PATCH /api/todos/{id}/complete` and `/incomplete`; FR-016.

- [ ] T025 [US7] Add completion toggle UI and styling (paths: `frontend/app/(app)/todos/components/TodoItem.tsx`)
  - Preconditions: T024 complete.
  - Expected outcome: UI toggles; completed todos visually distinct.
  - Artifacts: Component updates.
  - References: Spec FR-013, FR-030; User Story 7 scenarios.

## Phase 10: Polish & Cross-Cutting Concerns

- [ ] T026 Add consistent frontend error display and empty states across pages (paths: `frontend/app/(app)/todos/components/ErrorBanner.tsx`)
  - Preconditions: US flows implemented.
  - Expected outcome: User-friendly errors with no stack traces; empty state messaging.
  - Artifacts: Shared UI components.
  - References: Spec FR-031, FR-038, FR-039.

- [ ] T027 Ensure responsive layout on mobile + laptop (paths: `frontend/app/globals.css` or component styles)
  - Preconditions: UI implemented.
  - Expected outcome: UI works on mobile and laptop as per FR-032.
  - Artifacts: CSS/layout updates.
  - References: Spec FR-032.

- [ ] T028 Validate end-to-end flows and document local dev run steps (paths: `specs/002-phase2-webapp/quickstart.md`)
  - Preconditions: All tasks done.
  - Expected outcome: Repro steps for signup/signin/todos; clear local dev config.
  - Artifacts: `specs/002-phase2-webapp/quickstart.md`.
  - References: Success Criteria SC-001..SC-010.

---

## Dependencies & Execution Order

- Phase 1 → Phase 2 → US1/US2 → US3 → US4/US5/US7 → US6 → Polish.
- Tasks touching the same file (e.g., `backend/src/todo_app/api/todos.py`, `frontend/app/(app)/todos/components/TodoItem.tsx`) must be executed sequentially.

## Parallel Opportunities

- T002 and T003 can be done in parallel after T001.
- After Phase 2, frontend UI tasks and backend endpoint tasks can be parallelized by different contributors.
