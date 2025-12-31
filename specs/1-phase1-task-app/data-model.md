# Data Model: Task Entity

This document defines the data model for the Phase I Task Management Console Application.

## Task Entity

### Overview

The `Task` entity represents a single todo item in the user's task list. It is a simple in-memory data structure with no persistent storage.

### Attributes

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-generated | Unique identifier, sequential starting from 1 |
| `title` | str | Yes | N/A | Brief description of the task (non-empty) |
| `description` | str | No | `""` | Optional detailed information about the task |
| `status` | str | Yes | `"incomplete"` | Either `"complete"` or `"incomplete"` |
| `created_at` | datetime | Yes | UTC now | Timestamp when the task was created |

### Relationships

The Task entity has no relationships to other entities in Phase I. It is a standalone entity stored in a simple list.

### Validation Rules

1. **ID Validation**:
   - Must be a positive integer
   - Must be unique within the task list
   - Never reused during a session (even after deletion)

2. **Title Validation**:
   - Must be a non-empty string after stripping whitespace
   - Maximum length: 200 characters (practical limit for console display)

3. **Description Validation**:
   - Optional; defaults to empty string
   - If provided, must be a string
   - Maximum length: 1000 characters (practical limit)

4. **Status Validation**:
   - Must be either `"complete"` or `"incomplete"`
   - Defaults to `"incomplete"` for new tasks

5. **Created At Validation**:
   - Must be a valid UTC datetime
   - Set automatically on task creation, never modified

### State Transitions

The Task entity has a single state transition:

```
incomplete <--> complete
```

A task can be toggled between these two states using the "Mark Complete/Incomplete" operation.

### Python Implementation

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional

@dataclass
class Task:
    """Represents a single task in the todo list."""

    title: str
    description: str = ""
    status: str = "incomplete"
    id: int = 0  # 0 means not yet assigned
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        """Validate after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if self.status not in ("complete", "incomplete"):
            raise ValueError("Task status must be 'complete' or 'incomplete'")

        if len(self.title) > 200:
            raise ValueError("Task title cannot exceed 200 characters")

        if len(self.description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")

        # Ensure title is stripped
        self.title = self.title.strip()

    def mark_complete(self) -> None:
        """Mark this task as complete."""
        self.status = "complete"

    def mark_incomplete(self) -> None:
        """Mark this task as incomplete."""
        self.status = "incomplete"

    def toggle_status(self) -> None:
        """Toggle between complete and incomplete."""
        self.status = "incomplete" if self.status == "complete" else "complete"

    def update_title(self, new_title: str) -> None:
        """Update the task title."""
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")
        self.title = new_title.strip()

    def update_description(self, new_description: str) -> None:
        """Update the task description."""
        if len(new_description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")
        self.description = new_description

    def to_display_string(self) -> str:
        """Return a formatted string for display."""
        status_icon = "[X]" if self.status == "complete" else "[ ]"
        desc_str = f"\n    Description: {self.description}" if self.description else ""
        return f"{status_icon} #{self.id}: {self.title}{desc_str}"
```

### In-Memory Storage

Tasks are stored in a Python list in the `TaskService`:

```python
class TaskService:
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id: int = 1
```

The `_next_id` counter ensures unique ID assignment, and the `_tasks` list maintains insertion order for display.
