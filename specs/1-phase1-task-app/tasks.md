# Tasks: Phase 1 - Basic Task Management Console Application

**Input**: Design documents from `/specs/1-phase1-task-app/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/
**Tests**: Include test tasks for all user stories (Red-Green-Refactor)

**Organization**: Tasks are grouped by phase to enable incremental delivery

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- All tasks reference specific sections from spec.md and plan.md

---

## Phase 1: Project Setup

**Purpose**: Initialize project structure per plan.md

### T001 [P] Create project directory structure

**Description**: Create the todo_app package and tests directory structure per plan.md

**Preconditions**:
- None

**Expected Output**:
- Directory structure created:
  - `todo_app/__init__.py`
  - `todo_app/models/__init__.py`
  - `todo_app/services/__init__.py`
  - `todo_app/cli/__init__.py`
  - `tests/unit/__init__.py`
  - `tests/integration/__init__.py`

**Artifacts**:
- Created: `todo_app/__init__.py`
- Created: `todo_app/models/__init__.py`
- Created: `todo_app/services/__init__.py`
- Created: `todo_app/cli/__init__.py`
- Created: `tests/unit/__init__.py`
- Created: `tests/integration/__init__.py`

**References**:
- plan.md: "Project Structure" section

---

### T002 [P] Create package __init__.py files with docstrings

**Description**: Add package documentation to all __init__.py files

**Preconditions**:
- T001 complete

**Expected Output**:
- Each __init__.py contains appropriate package docstring

**Artifacts**:
- Modified: `todo_app/__init__.py`
- Modified: `todo_app/models/__init__.py`
- Modified: `todo_app/services/__init__.py`
- Modified: `todo_app/cli/__init__.py`

**References**:
- plan.md: "Source Code" structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story
**CRITICAL**: No user story work can begin until this phase is complete

### T003 [P] Create Task dataclass model

**Description**: Implement Task dataclass in todo_app/models/task.py per data-model.md

**Preconditions**:
- T002 complete

**Expected Output**:
- Task dataclass with:
  - id: int (default 0, auto-assigned)
  - title: str (required, validated non-empty)
  - description: str (optional, default "")
  - status: str (default "incomplete")
  - created_at: datetime (default UTC now)
- Validation in `__post_init__` for title, status
- Helper methods: mark_complete(), mark_incomplete(), toggle_status()
- Helper method: to_display_string() for CLI display

**Artifacts**:
- Created: `todo_app/models/task.py`
- Tests: `tests/unit/test_task.py` (Red-Green-Refactor)

**References**:
- spec.md: "Key Entities" - Task attributes
- spec.md: FR-001, FR-002, FR-003, FR-004, FR-011
- data-model.md: "Python Implementation" section
- data-model.md: "Validation Rules" section

---

### T004 [P] Create TaskService with in-memory storage

**Description**: Implement TaskService in todo_app/services/task_service.py per plan.md and research.md

**Preconditions**:
- T003 complete (depends on Task model)

**Expected Output**:
- TaskService class with:
  - `_tasks: list[Task]` - in-memory storage
  - `_next_id: int` - sequential ID counter starting at 1
- Methods:
  - `add_task(title, description) -> Task`
  - `get_all_tasks() -> list[Task]`
  - `get_task(task_id) -> Task` (raises TaskNotFoundError)
  - `update_task(task_id, title, description)` (raises errors)
  - `delete_task(task_id)` (raises TaskNotFoundError)
  - `toggle_task_status(task_id)` (raises TaskNotFoundError)

**Error Types**:
- `TaskNotFoundError(ValueError)` - invalid task ID
- `EmptyTaskListError(ValueError)` - list is empty

**Artifacts**:
- Created: `todo_app/services/task_service.py`
- Tests: `tests/unit/test_task_service.py` (Red-Green-Refactor)

**References**:
- spec.md: Functional Requirements FR-001 to FR-010
- plan.md: "Decision: In-Memory Storage Using Python List"
- plan.md: "Decision: Sequential Integer ID Generation"
- data-model.md: "In-Memory Storage" section
- research.md: "Decision: Separation of Concerns"

---

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1)

**Goal**: Users can add new tasks with title and optional description
**Independent Test**: Run application, select "Add Task", enter details, verify task created

### T005 [US1] Write unit tests for Add Task

**Description**: Write tests for TaskService.add_task() method

**Preconditions**:
- T004 complete

**Expected Output**:
- Tests cover:
  - Adding task with title only
  - Adding task with title and description
  - Task gets unique ID
  - Task status defaults to "incomplete"
  - Validation error on empty title
  - Validation error on title > 200 chars
  - Validation error on description > 1000 chars

**Artifacts**:
- Modified: `tests/unit/test_task_service.py` (add tests for add_task)

**References**:
- spec.md: User Story 1 - Add New Task
- spec.md: FR-001, FR-002, FR-003, FR-004, FR-011
- contracts/cli-operations.yaml: OP-001 Add Task

---

### T006 [US1] Implement Add Task CLI

**Description**: Implement add_task() function in todo_app/cli/menu.py

**Preconditions**:
- T004 complete

**Expected Output**:
- add_task() function that:
  - Prompts for task title (required)
  - Prompts for description (optional, press Enter to skip)
  - Validates title is not empty
  - Calls task_service.add_task()
  - Displays confirmation with task ID

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add add_task function)
- Tests: `tests/integration/test_cli.py` (add CLI integration tests)

**References**:
- spec.md: User Story 1 - Add New Task acceptance scenarios
- contracts/cli-operations.yaml: OP-001 Add Task input/output

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Users can see all tasks with their details and completion status
**Independent Test**: Add multiple tasks, select "View Tasks", verify all display correctly

### T007 [US2] Write unit tests for View Tasks

**Description**: Write tests for TaskService.get_all_tasks() method

**Preconditions**:
- T004 complete

**Expected Output**:
- Tests cover:
  - Empty list returns empty list
  - Single task returns list with one task
  - Multiple tasks returns all tasks in order
  - Task attributes are preserved (id, title, description, status, created_at)

**Artifacts**:
- Modified: `tests/unit/test_task_service.py` (add tests for get_all_tasks)

**References**:
- spec.md: User Story 2 - View Task List
- spec.md: FR-005
- contracts/cli-operations.yaml: OP-002 View Tasks

---

### T008 [US2] Implement View Tasks CLI

**Description**: Implement view_tasks() function in todo_app/cli/menu.py

**Preconditions**:
- T004 complete

**Expected Output**:
- view_tasks() function that:
  - Calls task_service.get_all_tasks()
  - If empty: displays "No tasks in your list..."
  - If not empty: displays each task with:
    - Status icon ([X] or [ ])
    - Task ID
    - Title
    - Description (if present)
  - Displays summary: "Total: X tasks (Y complete, Z incomplete)"

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add view_tasks function)
- Tests: `tests/integration/test_cli.py` (add view tasks integration tests)

**References**:
- spec.md: User Story 2 - View Task List acceptance scenarios
- contracts/cli-operations.yaml: OP-002 View Tasks output format

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status
**Independent Test**: Add task, mark complete, verify status change, mark incomplete, verify change back

### T009 [US3] Write unit tests for Toggle Status

**Description**: Write tests for TaskService.toggle_task_status() method

**Preconditions**:
- T004 complete

**Expected Output**:
- Tests cover:
  - Incomplete task becomes complete
  - Complete task becomes incomplete
  - Error on invalid task ID
  - Error on empty task list

**Artifacts**:
- Modified: `tests/unit/test_task_service.py` (add tests for toggle_task_status)

**References**:
- spec.md: User Story 3 - Mark Task Complete or Incomplete
- spec.md: FR-006, FR-007
- contracts/cli-operations.yaml: OP-005 Mark Complete/Incomplete

---

### T010 [US3] Implement Toggle Status CLI

**Description**: Implement toggle_task_status_cli() function in todo_app/cli/menu.py

**Preconditions**:
- T004 complete

**Expected Output**:
- toggle_task_status_cli() function that:
  - Prompts for task ID
  - Validates ID is numeric
  - Calls task_service.toggle_task_status()
  - Displays confirmation: "Task #X marked as complete/incomplete"
  - Displays error on invalid ID

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add toggle function)
- Tests: `tests/integration/test_cli.py` (add toggle integration tests)

**References**:
- spec.md: User Story 3 - Mark Task Complete or Incomplete acceptance scenarios
- contracts/cli-operations.yaml: OP-005 Mark Complete/Incomplete

---

**Checkpoint**: User Stories 1, 2, 3 complete - core functionality working

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Users can edit task title and/or description
**Independent Test**: Add task, update its title/description, verify changes

### T011 [US4] Write unit tests for Update Task

**Description**: Write tests for TaskService.update_task() method

**Preconditions**:
- T004 complete

**Expected Output**:
- Tests cover:
  - Updating title only
  - Updating description only
  - Updating both title and description
  - Validation error on empty title
  - Error on invalid task ID
  - Original values preserved when not updating

**Artifacts**:
- Modified: `tests/unit/test_task_service.py` (add tests for update_task)

**References**:
- spec.md: User Story 4 - Update Task
- spec.md: FR-008, FR-009, FR-011
- contracts/cli-operations.yaml: OP-003 Update Task

---

### T012 [US4] Implement Update Task CLI

**Description**: Implement update_task_cli() function in todo_app/cli/menu.py

**Preconditions**:
- T004 complete

**Expected Output**:
- update_task_cli() function that:
  - Prompts for task ID
  - Prompts for what to update (1=title, 2=description, 3=both)
  - Prompts for new values
  - Validates title is not empty
  - Calls task_service.update_task()
  - Displays confirmation with old and new values
  - Displays error on invalid ID or empty title

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add update function)
- Tests: `tests/integration/test_cli.py` (add update integration tests)

**References**:
- spec.md: User Story 4 - Update Task acceptance scenarios
- contracts/cli-operations.yaml: OP-003 Update Task input/output

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks from the list
**Independent Test**: Add multiple tasks, delete one, verify it no longer appears

### T013 [US5] Write unit tests for Delete Task

**Description**: Write tests for TaskService.delete_task() method

**Preconditions**:
- T004 complete

**Expected Output**:
- Tests cover:
  - Deleting task removes it from list
  - Other tasks remain unchanged
  - Error on invalid task ID
  - Error on empty task list

**Artifacts**:
- Modified: `tests/unit/test_task_service.py` (add tests for delete_task)

**References**:
- spec.md: User Story 5 - Delete Task
- spec.md: FR-010
- contracts/cli-operations.yaml: OP-004 Delete Task

---

### T014 [US5] Implement Delete Task CLI

**Description**: Implement delete_task_cli() function in todo_app/cli/menu.py

**Preconditions**:
- T004 complete

**Expected Output**:
- delete_task_cli() function that:
  - Prompts for task ID
  - Validates ID is numeric
  - Calls task_service.delete_task()
  - Displays confirmation: "Task #X deleted successfully"
  - Displays error on invalid ID or empty list

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add delete function)
- Tests: `tests/integration/test_cli.py` (add delete integration tests)

**References**:
- spec.md: User Story 5 - Delete Task acceptance scenarios
- contracts/cli-operations.yaml: OP-004 Delete Task input/output

---

## Phase 8: CLI Menu System and Application Flow

**Purpose**: Connect all features with menu navigation and application lifecycle

### T015 [P] Implement main application loop

**Description**: Create main.py with menu loop and application lifecycle

**Preconditions**:
- T006, T008, T010, T012, T014 complete (all CLI functions)

**Expected Output**:
- main.py with:
  - Display welcome message
  - Main loop showing menu options 1-6
  - Input validation for menu choice (1-6)
  - Route to appropriate CLI function
  - Handle invalid choices with error message
  - Clean exit on option 6

**Menu Options**:
1. Add Task → calls add_task()
2. View Tasks → calls view_tasks()
3. Update Task → calls update_task_cli()
4. Delete Task → calls delete_task_cli()
5. Mark Complete/Incomplete → calls toggle_task_status_cli()
6. Exit → displays goodbye, terminates

**Artifacts**:
- Created: `todo_app/main.py`
- Integration test: Full CLI workflow

**References**:
- plan.md: "Decision: Menu-Based CLI with Input Loop"
- contracts/cli-operations.yaml: Menu Structure

---

### T016 [P] Implement input validation utilities

**Description**: Add validation functions in todo_app/cli/menu.py for error handling

**Preconditions**:
- None (can be done in parallel)

**Expected Output**:
- Helper functions:
  - `get_valid_choice(prompt, valid_options) -> str`
  - `get_non_empty_input(prompt) -> str`
  - `get_optional_input(prompt) -> str`
  - `get_task_id_input(prompt) -> int`

**Error Messages** (per contracts):
- "Invalid choice. Please enter a number between 1 and 6."
- "Invalid ID. Please enter a number."
- "Task with ID {id} not found"
- "Task title cannot be empty"
- "No tasks in your list. Add a task to get started!"
- "Error: No tasks exist. Add a task first."

**Artifacts**:
- Modified: `todo_app/cli/menu.py` (add validation functions)

**References**:
- spec.md: FR-012 - Error handling requirements
- contracts/cli-operations.yaml: "Error Handling" section

---

## Phase 9: Polish and Integration

**Purpose**: Ensure all components work together, validate against contracts

### T017 [P] Run all unit tests

**Description**: Execute full unit test suite

**Preconditions**:
- T003, T004, T005, T007, T009, T011, T013 complete

**Expected Output**:
- All unit tests pass:
  - tests/unit/test_task.py
  - tests/unit/test_task_service.py

**Artifacts**:
- Test execution report

**References**:
- spec.md: Success Criteria SC-003 (100% operations work with valid input)

---

### T018 [P] Run all integration tests

**Description**: Execute CLI integration tests

**Preconditions**:
- T006, T008, T010, T012, T014, T015 complete

**Expected Output**:
- All integration tests pass:
  - tests/integration/test_cli.py

**Artifacts**:
- Test execution report

**References**:
- spec.md: Success Criteria SC-005 (all 5 core operations available)

---

### T019 [P] Manual validation against contracts

**Description**: Run application and validate all CLI operations against contracts/cli-operations.yaml

**Preconditions**:
- T015 complete (application runs)

**Expected Output**:
- Validation checklist completed:
  - [ ] Add Task (OP-001) works as specified
  - [ ] View Tasks (OP-002) works as specified
  - [ ] Update Task (OP-003) works as specified
  - [ ] Delete Task (OP-004) works as specified
  - [ ] Mark Complete/Incomplete (OP-005) works as specified
  - [ ] Exit (OP-006) works as specified
  - [ ] All error messages match contracts

**Artifacts**:
- Validation checklist completed

**References**:
- contracts/cli-operations.yaml: All operation contracts

---

### T020 Final cleanup and documentation

**Description**: Review code for consistency, add any missing docstrings

**Preconditions**:
- All previous tasks complete

**Expected Output**:
- All functions have docstrings
- Code follows Python conventions (PEP 8)
- Application runs successfully from `python main.py`

**Artifacts**:
- Modified: Any files needing cleanup

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Phase 1: Setup | None | Phase 2 |
| Phase 2: Foundational | Phase 1 | All User Stories |
| Phase 3: US1 (Add) | Phase 2 | Phase 9 |
| Phase 4: US2 (View) | Phase 2 | Phase 9 |
| Phase 5: US3 (Toggle) | Phase 2 | Phase 9 |
| Phase 6: US4 (Update) | Phase 2 | Phase 9 |
| Phase 7: US5 (Delete) | Phase 2 | Phase 9 |
| Phase 8: CLI Flow | US1-US5 complete | Phase 9 |
| Phase 9: Polish | All previous | Done |

### Parallel Opportunities

- Phase 1 tasks T001, T002 can run in parallel
- Phase 2 tasks T003, T004 can run in parallel (different files)
- User Stories (Phases 3-7) can run in parallel after Phase 2 complete
- Polish tasks (Phase 9) T017, T018, T019 can run in parallel

### Execution Strategy

1. Complete Phase 1 (Setup) - 2 tasks
2. Complete Phase 2 (Foundational) - 2 tasks, **BLOCKING**
3. Complete all P1 User Stories (Phases 3-5) - 6 tasks
4. Complete P2 User Stories (Phases 6-7) - 4 tasks
5. Complete CLI Flow (Phase 8) - 2 tasks
6. Complete Polish (Phase 9) - 4 tasks

**Total Tasks**: 20

---

## Implementation Notes

- Follow Red-Green-Refactor: Write failing test first, implement minimal code to pass, then refactor
- Commit after each task or logical group
- All user stories should be independently testable
- Reference contracts/cli-operations.yaml for exact input/output formats
- No future phase features or concepts should be introduced
