# Quickstart: Phase 1 Task Management Console Application

This guide helps developers set up and run the Phase I Task Management Console Application.

## Prerequisites

- Python 3.11 or higher
- No external dependencies required (uses standard library only)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todu-app

# Navigate to project directory
cd todo_app

# Verify Python version
python --version  # Should be 3.11+
```

## Running the Application

```bash
# Run from the todo_app directory
python main.py

# Or from the repository root
python -m todo_app.main
```

## Project Structure

```
todo_app/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── models/
│   └── task.py          # Task dataclass definition
├── services/
│   └── task_service.py  # Business logic for task operations
└── cli/
    └── menu.py          # Menu system and user interaction
```

## Running Tests

```bash
# From repository root or todo_app directory
python -m pytest tests/           # If pytest is installed
python -m unittest discover tests # Using standard library
```

## Development Workflow

1. **Read the specification**: `specs/1-phase1-task-app/spec.md`
2. **Review the plan**: `specs/1-phase1-task-app/plan.md`
3. **Check data model**: `specs/1-phase1-task-app/data-model.md`
4. **Review contracts**: `specs/1-phase1-task-app/contracts/cli-operations.yaml`
5. **Get tasks**: Run `/sp.tasks` to generate implementation tasks
6. **Implement**: Follow the Red-Green-Refactor cycle

## Code Standards

This project follows the Evolution of Todo Constitution:

- **Clean Architecture**: Models, services, and CLI are separate
- **Testable**: Business logic can be tested without CLI
- **Error Handling**: Use exceptions for invalid operations
- **No Feature Creep**: Only implement Phase I features

## Quick Reference

### Task Operations

| Operation | Method | Description |
|-----------|--------|-------------|
| Add | `task_service.add_task(title, description)` | Create new task |
| View | `task_service.get_all_tasks()` | Return all tasks |
| Update | `task_service.update_task(id, title, description)` | Modify task |
| Delete | `task_service.delete_task(id)` | Remove task |
| Toggle | `task_service.toggle_task_status(id)` | Flip completion |

### Task Status Values

- `"incomplete"` - Task not yet done (default)
- `"complete"` - Task finished

### Error Handling

```python
from services.task_service import TaskService, TaskNotFoundError, EmptyTaskListError

service = TaskService()

try:
    task = service.get_task(99)
except TaskNotFoundError:
    print("Task not found")
except EmptyTaskListError:
    print("No tasks exist")
```

## Next Steps

After implementation:
1. Run all unit tests: `pytest tests/unit/`
2. Run integration tests: `pytest tests/integration/`
3. Test manually by running: `python main.py`
4. Verify against contracts: `contracts/cli-operations.yaml`
