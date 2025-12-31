"""TaskService for managing in-memory task operations."""

from typing import Optional
from todo_app.models.task import Task


class TaskNotFoundError(ValueError):
    """Raised when a task ID is not found."""

    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class EmptyTaskListError(ValueError):
    """Raised when the task list is empty but an operation requires tasks."""

    pass


class TaskService:
    """Service for managing tasks in memory."""

    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the in-memory list.

        Args:
            title: The task title (required, non-empty)
            description: Optional task description

        Returns:
            The created Task with assigned ID

        Raises:
            ValueError: If title is empty or too long, or description too long
        """
        task = Task(title=title, description=description)
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks in the list.

        Returns:
            List of all tasks in insertion order
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Task:
        """
        Get a task by its ID.

        Args:
            task_id: The task ID to find

        Returns:
            The Task with the given ID

        Raises:
            TaskNotFoundError: If task ID not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(task_id)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Task:
        """
        Update a task's title and/or description.

        Args:
            task_id: The task ID to update
            title: New title (if provided, must be non-empty)
            description: New description (if provided)

        Returns:
            The updated Task

        Raises:
            TaskNotFoundError: If task ID not found
            ValueError: If title is empty
        """
        task = self.get_task(task_id)

        if title is not None:
            task.update_title(title)

        if description is not None:
            task.update_description(description)

        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by its ID.

        Args:
            task_id: The task ID to delete

        Raises:
            TaskNotFoundError: If task ID not found
        """
        task = self.get_task(task_id)
        self._tasks.remove(task)

    def toggle_task_status(self, task_id: int) -> Task:
        """
        Toggle a task's completion status.

        Args:
            task_id: The task ID to toggle

        Returns:
            The updated Task

        Raises:
            TaskNotFoundError: If task ID not found
        """
        task = self.get_task(task_id)
        task.toggle_status()
        return task
