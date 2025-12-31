# Research: Phase 1 Technical Decisions

This document captures technical decisions made for the Phase I console application, with rationale and alternatives considered.

## Decision: In-Memory Storage Using Python List

**Decision**: Use a Python list (`list[Task]`) to store tasks in memory.

**Rationale**:
- Simplest possible approach for Phase I constraints
- No external dependencies required
- List operations (append, filter, delete by index) are efficient for typical session sizes (<100 tasks)
- Natural fit for Python's idiomatic patterns

**Alternatives Considered**:
1. **Dictionary with ID as key**: Would provide O(1) lookup by ID, but adds complexity for iteration order
2. **Set**: Cannot store duplicate objects, and we may want to allow identical task titles
3. **External database**: Violates Phase I constraints (no databases)

**Decision**: List is sufficient and preferred for simplicity.

## Decision: Sequential Integer ID Generation

**Decision**: Use a counter variable (`next_task_id`) that increments for each new task.

**Rationale**:
- Simple to implement and understand
- IDs are deterministic and predictable
- Matches spec requirement for auto-incremented IDs starting from 1
- No ID reuse within a session (avoids confusion)

**Alternatives Considered**:
1. **UUID**: Overkill for single-user, single-session use case
2. **Timestamp-based**: Risk of collision in rapid task creation
3. **Random ID**: Non-deterministic, harder to test

**Decision**: Sequential integer is optimal for Phase I.

## Decision: Python dataclass for Task Model

**Decision**: Use `dataclasses.dataclass` for the Task model.

**Rationale**:
- Built-in Python feature (no dependencies)
- Auto-generates `__init__`, `__eq__`, `__repr__`
- Type hints integrate with IDEs and mypy
- Clean, immutable-ish representation

**Alternatives Considered**:
1. **Pydantic model**: Requires external dependency, overkill for simple use case
2. **NamedTuple**: Immutable, but less flexible for future changes
3. **Plain class**: More boilerplate code

**Decision**: dataclass provides best balance of simplicity and functionality.

## Decision: Menu-Based CLI with Input Loop

**Decision**: Implement a main loop that displays a numbered menu and processes user choices.

**Rationale**:
- Matches spec requirement for "menu-based" interaction
- Clear, discoverable interface for users
- Simple to implement with standard library (`input()` function)

**Alternatives Considered**:
1. **Argparse-based CLI**: More complex, better for command-line arguments but less interactive
2. **REPL-style**: Single command per line, but menu is more intuitive for casual users
3. **GUI/TUI**: Would require external libraries (curses, rich, etc.)

**Decision**: Simple numbered menu is optimal for the target use case.

## Decision: Separation of Concerns (Models/Services/CLI)

**Decision**: Split code into three modules:
- `models/task.py`: Task dataclass only
- `services/task_service.py`: Business logic (add, update, delete, toggle)
- `cli/menu.py`: User interaction and display

**Rationale**:
- Follows clean architecture principles from constitution
- Business logic is testable without CLI
- Changes to UI don't affect data model
- Sets foundation for future phases (when we might add API layer)

**Alternatives Considered**:
1. **Single file**: Simpler initially, but becomes unmaintainable as features grow
2. **Class-based with all-in-one**: Monolithic objects with mixed responsibilities

**Decision**: Module separation provides good balance of simplicity and maintainability.

## Decision: Error Handling Strategy

**Decision**: Use ValueError exceptions for invalid operations, caught at CLI layer with user-friendly messages.

**Rationale**:
- Clear separation between "business logic errors" (invalid ID, empty title) and system errors
- Exceptions propagate up naturally through service layer
- CLI layer can catch and format messages appropriately

**Error Cases Identified**:
| Error Condition | Exception Type | User Message |
|-----------------|----------------|--------------|
| Invalid task ID | ValueError | "Task with ID X not found" |
| Empty task title | ValueError | "Task title cannot be empty" |
| Non-numeric ID input | ValueError | "Invalid ID format. Please enter a number." |
| Empty task list | N/A (handled in view) | "No tasks in list. Add a task to get started." |

**Alternatives Considered**:
1. **Return error codes**: More complex calling patterns, harder to read
2. **Global error handler**: Over-engineered for simple console app

**Decision**: Exception-based error handling is clean and Pythonic.

## Decision: UTC Timestamps for Task Creation

**Decision**: Use `datetime.utcnow()` (or `datetime.now(timezone.utc)` for Python 3.11+) for task creation timestamps.

**Rationale**:
- Consistent regardless of user timezone
- Simple built-in functionality
- Meets spec requirement for tracking when tasks were created

**Alternatives Considered**:
1. **Local timezone**: Would show different times depending on system configuration
2. **Unix timestamp**: Less human-readable for debugging

**Decision**: UTC timestamp is the standard practice and simplest approach.

## Decision: No External Testing Framework Required

**Decision**: Use Python's built-in `unittest` module for testing (pytest optional).

**Rationale**:
- No external dependencies required for Phase I
- Built-in `unittest` is sufficient for simple unit and integration tests
- pytest can be used if available (backward compatible)

**Alternatives Considered**:
1. **pytest only**: External dependency, adds complexity to setup
2. **Third-party mock library**: Overkill for simple tests

**Decision**: Standard library unittest is sufficient for Phase I testing needs.
