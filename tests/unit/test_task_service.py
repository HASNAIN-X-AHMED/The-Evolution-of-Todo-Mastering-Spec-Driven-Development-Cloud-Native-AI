"""Unit tests for the TaskService class."""

import unittest
from todo_app.services.task_service import TaskService, TaskNotFoundError, EmptyTaskListError
from todo_app.models.task import Task


class TestTaskService(unittest.TestCase):
    """Test cases for the TaskService class."""

    def setUp(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()

    # Tests for add_task (T005)

    def test_add_task_with_title_only(self):
        """Test adding a task with title only."""
        task = self.service.add_task("Buy groceries")
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, "incomplete")
        self.assertEqual(task.id, 1)  # First task gets ID 1

    def test_add_task_with_title_and_description(self):
        """Test adding a task with title and description."""
        task = self.service.add_task("Buy groceries", "Milk, eggs, bread")
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, eggs, bread")
        self.assertEqual(task.id, 1)

    def test_add_task_unique_ids(self):
        """Test that each task gets a unique ID."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_add_task_status_defaults_to_incomplete(self):
        """Test that new tasks default to incomplete status."""
        task = self.service.add_task("Test task")
        self.assertEqual(task.status, "incomplete")

    def test_add_task_empty_title_raises_error(self):
        """Test that empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.service.add_task("")
        self.assertIn("cannot be empty", str(context.exception))

    def test_add_task_title_exceeds_max_length(self):
        """Test that title > 200 chars raises ValueError."""
        long_title = "x" * 201
        with self.assertRaises(ValueError):
            self.service.add_task(long_title)

    def test_add_task_description_exceeds_max_length(self):
        """Test that description > 1000 chars raises ValueError."""
        long_desc = "x" * 1001
        with self.assertRaises(ValueError):
            self.service.add_task("Test", long_desc)

    # Tests for get_all_tasks (T007)

    def test_get_all_tasks_empty(self):
        """Test get_all_tasks returns empty list for new service."""
        tasks = self.service.get_all_tasks()
        self.assertEqual(tasks, [])

    def test_get_all_tasks_single_task(self):
        """Test get_all_tasks with one task."""
        self.service.add_task("Task 1")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Task 1")

    def test_get_all_tasks_multiple_tasks(self):
        """Test get_all_tasks returns all tasks in order."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        self.service.add_task("Task 3")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_get_all_tasks_preserves_attributes(self):
        """Test that task attributes are preserved in get_all_tasks."""
        task = self.service.add_task("Task", "Description")
        task.mark_complete()  # Set to complete after creation
        tasks = self.service.get_all_tasks()
        task = tasks[0]
        self.assertEqual(task.title, "Task")
        self.assertEqual(task.description, "Description")
        self.assertEqual(task.status, "complete")

    # Tests for get_task (implicit)

    def test_get_task_valid_id(self):
        """Test getting a task by valid ID."""
        self.service.add_task("Task 1")
        task = self.service.get_task(1)
        self.assertEqual(task.title, "Task 1")

    def test_get_task_invalid_id_raises_error(self):
        """Test that invalid ID raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task(999)

    # Tests for toggle_task_status (T009)

    def test_toggle_incomplete_to_complete(self):
        """Test toggling incomplete task to complete."""
        self.service.add_task("Task")
        self.service.toggle_task_status(1)
        task = self.service.get_task(1)
        self.assertEqual(task.status, "complete")

    def test_toggle_complete_to_incomplete(self):
        """Test toggling complete task to incomplete."""
        task = self.service.add_task("Task")
        task.mark_complete()  # Set to complete first
        self.service.toggle_task_status(1)
        task = self.service.get_task(1)
        self.assertEqual(task.status, "incomplete")

    def test_toggle_invalid_id_raises_error(self):
        """Test that invalid ID raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.toggle_task_status(999)

    # Tests for update_task (T011)

    def test_update_title_only(self):
        """Test updating only the title."""
        self.service.add_task("Old title")
        self.service.update_task(1, title="New title")
        task = self.service.get_task(1)
        self.assertEqual(task.title, "New title")

    def test_update_description_only(self):
        """Test updating only the description."""
        self.service.add_task("Task")
        self.service.update_task(1, description="New description")
        task = self.service.get_task(1)
        self.assertEqual(task.description, "New description")

    def test_update_both_title_and_description(self):
        """Test updating both title and description."""
        self.service.add_task("Task", "Old desc")
        self.service.update_task(1, title="New title", description="New desc")
        task = self.service.get_task(1)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "New desc")

    def test_update_preserves_other_fields(self):
        """Test that updating title preserves description and vice versa."""
        self.service.add_task("Title", "Description")
        self.service.update_task(1, title="New Title")
        task = self.service.get_task(1)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "Description")

    def test_update_empty_title_raises_error(self):
        """Test that empty title raises ValueError."""
        self.service.add_task("Task")
        with self.assertRaises(ValueError) as context:
            self.service.update_task(1, title="")
        self.assertIn("cannot be empty", str(context.exception))

    def test_update_invalid_id_raises_error(self):
        """Test that invalid ID raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.update_task(999, title="New title")

    # Tests for delete_task (T013)

    def test_delete_task_removes_from_list(self):
        """Test that delete removes the task."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        self.service.delete_task(1)
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 2)

    def test_delete_task_other_tasks_unchanged(self):
        """Test that deleting one task doesn't affect others."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        self.service.add_task("Task 3")
        self.service.delete_task(2)
        task1 = self.service.get_task(1)
        task3 = self.service.get_task(3)
        self.assertEqual(task1.title, "Task 1")
        self.assertEqual(task3.title, "Task 3")

    def test_delete_invalid_id_raises_error(self):
        """Test that invalid ID raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.delete_task(999)

    def test_delete_last_task_leaves_empty_list(self):
        """Test that deleting the last task leaves empty list."""
        self.service.add_task("Task")
        self.service.delete_task(1)
        tasks = self.service.get_all_tasks()
        self.assertEqual(tasks, [])


if __name__ == "__main__":
    unittest.main()
