"""Task dataclass representing a single todo item."""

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
        # Strip and validate title
        self.title = self.title.strip()
        if not self.title:
            raise ValueError("Task title cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Task title cannot exceed 200 characters")

        # Validate status
        if self.status not in ("complete", "incomplete"):
            raise ValueError("Task status must be 'complete' or 'incomplete'")

        # Validate description length if provided
        if len(self.description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")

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
        new_title = new_title.strip()
        if not new_title:
            raise ValueError("Task title cannot be empty")
        if len(new_title) > 200:
            raise ValueError("Task title cannot exceed 200 characters")
        self.title = new_title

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
