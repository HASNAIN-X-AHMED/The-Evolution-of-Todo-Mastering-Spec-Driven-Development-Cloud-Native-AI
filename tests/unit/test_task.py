"""Unit tests for the Task dataclass."""

import unittest
from datetime import datetime, timezone
from todo_app.models.task import Task


class TestTask(unittest.TestCase):
    """Test cases for the Task dataclass."""

    def test_task_creation_with_title_only(self):
        """Test creating a task with only a title."""
        task = Task(title="Buy groceries")
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, "incomplete")
        self.assertEqual(task.id, 0)  # Not yet assigned
        self.assertIsInstance(task.created_at, datetime)

    def test_task_creation_with_title_and_description(self):
        """Test creating a task with title and description."""
        task = Task(title="Buy groceries", description="Milk, eggs, bread")
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, eggs, bread")
        self.assertEqual(task.status, "incomplete")

    def test_task_creation_with_custom_status(self):
        """Test creating a task with custom status."""
        task = Task(title="Buy groceries", status="complete")
        self.assertEqual(task.status, "complete")

    def test_task_validation_empty_title_raises_error(self):
        """Test that empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Task(title="")
        self.assertIn("cannot be empty", str(context.exception))

    def test_task_validation_whitespace_only_title_raises_error(self):
        """Test that whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Task(title="   ")
        self.assertIn("cannot be empty", str(context.exception))

    def test_task_validation_invalid_status_raises_error(self):
        """Test that invalid status raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Task(title="Test", status="invalid")
        self.assertIn("complete", str(context.exception))

    def test_task_title_max_length(self):
        """Test that title exceeding 200 chars raises ValueError."""
        long_title = "x" * 201
        with self.assertRaises(ValueError) as context:
            Task(title=long_title)
        self.assertIn("200", str(context.exception))

    def test_task_description_max_length(self):
        """Test that description exceeding 1000 chars raises ValueError."""
        long_desc = "x" * 1001
        with self.assertRaises(ValueError) as context:
            Task(title="Test", description=long_desc)
        self.assertIn("1000", str(context.exception))

    def test_mark_complete(self):
        """Test mark_complete() method."""
        task = Task(title="Test")
        task.mark_complete()
        self.assertEqual(task.status, "complete")

    def test_mark_incomplete(self):
        """Test mark_incomplete() method."""
        task = Task(title="Test", status="complete")
        task.mark_incomplete()
        self.assertEqual(task.status, "incomplete")

    def test_toggle_status_incomplete_to_complete(self):
        """Test toggle_status() from incomplete to complete."""
        task = Task(title="Test")
        task.toggle_status()
        self.assertEqual(task.status, "complete")

    def test_toggle_status_complete_to_incomplete(self):
        """Test toggle_status() from complete to incomplete."""
        task = Task(title="Test", status="complete")
        task.toggle_status()
        self.assertEqual(task.status, "incomplete")

    def test_update_title(self):
        """Test update_title() method."""
        task = Task(title="Old title")
        task.update_title("New title")
        self.assertEqual(task.title, "New title")

    def test_update_title_empty_raises_error(self):
        """Test that updating to empty title raises ValueError."""
        task = Task(title="Test")
        with self.assertRaises(ValueError) as context:
            task.update_title("")
        self.assertIn("cannot be empty", str(context.exception))

    def test_update_description(self):
        """Test update_description() method."""
        task = Task(title="Test")
        task.update_description("New description")
        self.assertEqual(task.description, "New description")

    def test_title_is_stripped(self):
        """Test that title whitespace is stripped."""
        task = Task(title="  Test title  ")
        self.assertEqual(task.title, "Test title")

    def test_to_display_string_incomplete(self):
        """Test to_display_string() for incomplete task."""
        task = Task(id=1, title="Test task")
        display = task.to_display_string()
        self.assertIn("[ ]", display)
        self.assertIn("#1", display)
        self.assertIn("Test task", display)

    def test_to_display_string_complete(self):
        """Test to_display_string() for complete task."""
        task = Task(id=1, title="Test task", status="complete")
        display = task.to_display_string()
        self.assertIn("[X]", display)

    def test_to_display_string_with_description(self):
        """Test to_display_string() includes description."""
        task = Task(id=1, title="Test task", description="Some details")
        display = task.to_display_string()
        self.assertIn("Some details", display)

    def test_task_equality(self):
        """Test Task equality based on all fields."""
        now = datetime.now(timezone.utc)
        task1 = Task(id=1, title="Test", created_at=now)
        task2 = Task(id=1, title="Test", created_at=now)
        self.assertEqual(task1, task2)

    def test_task_repr(self):
        """Test Task has a useful repr."""
        task = Task(id=1, title="Test")
        repr_str = repr(task)
        self.assertIn("Task", repr_str)
        self.assertIn("Test", repr_str)


if __name__ == "__main__":
    unittest.main()
