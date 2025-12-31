"""Integration tests for the CLI menu functions."""

import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from todo_app.services.task_service import TaskService, TaskNotFoundError


class TestCLIIntegration(unittest.TestCase):
    """Integration tests for CLI functions with the task service."""

    def setUp(self):
        """Reset the task service before each test."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        self.service = menu_module.task_service
        # Import functions after setting up the service
        self.add_task = menu_module.add_task
        self.view_tasks = menu_module.view_tasks
        self.update_task_cli = menu_module.update_task_cli
        self.delete_task_cli = menu_module.delete_task_cli
        self.toggle_task_status_cli = menu_module.toggle_task_status_cli

    # Tests for add_task CLI (T006)

    @patch('builtins.input', side_effect=['Buy groceries', 'Milk, eggs, bread'])
    def test_add_task_cli_success(self, mock_input):
        """Test add_task CLI with valid input."""
        self.add_task()
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Buy groceries")
        self.assertEqual(tasks[0].description, "Milk, eggs, bread")

    @patch('builtins.input', side_effect=['', 'Valid title', ''])
    def test_add_task_cli_empty_title_rejected(self, mock_input):
        """Test add_task CLI rejects empty title."""
        self.add_task()
        tasks = self.service.get_all_tasks()
        # After entering empty title, user enters valid title
        self.assertEqual(len(tasks), 1)

    # Tests for view_tasks CLI (T008)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', return_value='2')
    def test_view_tasks_empty_list(self, mock_input, mock_stdout):
        """Test view_tasks CLI with empty list."""
        self.view_tasks()
        output = mock_stdout.getvalue()
        self.assertIn("No tasks", output)

    @patch('sys.stdout', new_callable=StringIO)
    def test_view_tasks_with_tasks(self, mock_stdout):
        """Test view_tasks CLI displays tasks correctly."""
        self.service.add_task("Task 1", "Description 1")
        self.service.add_task("Task 2", "Description 2")
        self.view_tasks()
        output = mock_stdout.getvalue()
        self.assertIn("#1", output)
        self.assertIn("#2", output)
        self.assertIn("Task 1", output)
        self.assertIn("Task 2", output)
        self.assertIn("Total: 2 tasks", output)

    # Tests for toggle_task_status_cli (T010)

    @patch('builtins.input', return_value='1')
    def test_toggle_task_cli_complete(self, mock_input):
        """Test toggle task status to complete."""
        self.service.add_task("Task")
        self.toggle_task_status_cli()
        task = self.service.get_task(1)
        self.assertEqual(task.status, "complete")

    @patch('builtins.input', return_value='1')
    def test_toggle_task_cli_incomplete_to_complete(self, mock_input):
        """Test toggle task status from incomplete to complete."""
        self.service.add_task("Task")
        self.toggle_task_status_cli()
        task = self.service.get_task(1)
        self.assertEqual(task.status, "complete")

    @patch('builtins.input', return_value='999')
    def test_toggle_task_cli_invalid_id(self, mock_input):
        """Test toggle task CLI with invalid ID."""
        self.toggle_task_status_cli()
        # No crash, just error message

    # Tests for update_task_cli (T012)

    @patch('builtins.input', side_effect=['1', '3', 'New title', 'New description'])
    def test_update_task_cli_both(self, mock_input):
        """Test update task CLI updating both title and description."""
        self.service.add_task("Old title", "Old desc")
        self.update_task_cli()
        task = self.service.get_task(1)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "New description")

    @patch('builtins.input', side_effect=['1', '1', 'New title'])
    def test_update_task_cli_title_only(self, mock_input):
        """Test update task CLI updating only title."""
        self.service.add_task("Old title", "Old desc")
        self.update_task_cli()
        task = self.service.get_task(1)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "Old desc")

    @patch('builtins.input', return_value='999')
    def test_update_task_cli_invalid_id(self, mock_input):
        """Test update task CLI with invalid ID."""
        self.update_task_cli()
        # No crash, just error message

    # Tests for delete_task_cli (T014)

    @patch('builtins.input', return_value='1')
    def test_delete_task_cli_success(self, mock_input):
        """Test delete task CLI removes task."""
        self.service.add_task("Task")
        self.delete_task_cli()
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    @patch('builtins.input', return_value='1')
    def test_delete_task_cli_preserves_others(self, mock_input):
        """Test delete task CLI preserves other tasks."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        self.delete_task_cli()  # Deletes task 1
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Task 2")


class TestFullApplication(unittest.TestCase):
    """Tests for the full application flow."""

    @patch('builtins.input', side_effect=['1', 'Task 1', '', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_full_workflow_add_and_view(self, mock_stdout, mock_input):
        """Test full workflow: add task, view, exit."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        from todo_app.cli.menu import run_application
        run_application()
        output = mock_stdout.getvalue()
        self.assertIn("Task added successfully", output)
        self.assertIn("Task 1", output)

    @patch('builtins.input', side_effect=['1', 'Task 1', '', '5', '1', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_full_workflow_toggle(self, mock_stdout, mock_input):
        """Test full workflow: add, toggle complete, view."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        from todo_app.cli.menu import run_application
        run_application()
        output = mock_stdout.getvalue()
        self.assertIn("[X]", output)  # Task marked complete

    @patch('builtins.input', side_effect=['1', 'Task 1', '', '3', '1', '1', 'Updated task', '', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_full_workflow_update(self, mock_stdout, mock_input):
        """Test full workflow: add, update, view."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        from todo_app.cli.menu import run_application
        run_application()
        output = mock_stdout.getvalue()
        self.assertIn("Updated task", output)

    @patch('builtins.input', side_effect=['1', 'Task 1', '', '4', '1', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_full_workflow_delete(self, mock_stdout, mock_input):
        """Test full workflow: add, delete, view."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        from todo_app.cli.menu import run_application
        run_application()
        output = mock_stdout.getvalue()
        self.assertIn("deleted successfully", output)

    @patch('builtins.input', side_effect=['1', 'Task 1', '', '1', 'Task 2', 'Description 2', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_full_workflow_multiple_tasks(self, mock_stdout, mock_input):
        """Test adding multiple tasks and viewing them."""
        import todo_app.cli.menu as menu_module
        menu_module.task_service = TaskService()
        from todo_app.cli.menu import run_application
        run_application()
        output = mock_stdout.getvalue()
        self.assertIn("Task 1", output)
        self.assertIn("Task 2", output)
        self.assertIn("Total: 2 tasks", output)


class TestInputValidation(unittest.TestCase):
    """Tests for input validation functions."""

    def test_get_non_empty_input_valid(self):
        """Test get_non_empty_input with valid input."""
        from todo_app.cli.menu import get_non_empty_input
        with patch('builtins.input', return_value='  valid input  '):
            result = get_non_empty_input("Prompt: ")
        self.assertEqual(result, "valid input")

    def test_get_task_id_input_valid(self):
        """Test get_task_id_input with valid input."""
        from todo_app.cli.menu import get_task_id_input
        with patch('builtins.input', return_value='42'):
            result = get_task_id_input("Enter ID: ")
        self.assertEqual(result, 42)

    def test_get_task_id_input_invalid(self):
        """Test get_task_id_input with invalid (non-numeric) input."""
        from todo_app.cli.menu import get_task_id_input
        with patch('builtins.input', side_effect=['abc', '42']):
            result = get_task_id_input("Enter ID: ")
        self.assertEqual(result, 42)

    def test_get_valid_choice_valid(self):
        """Test get_valid_choice with valid input."""
        from todo_app.cli.menu import get_valid_choice
        with patch('builtins.input', return_value='2'):
            result = get_valid_choice("Choice: ", ("1", "2", "3"))
        self.assertEqual(result, "2")

    def test_get_valid_choice_invalid(self):
        """Test get_valid_choice with invalid input followed by valid."""
        from todo_app.cli.menu import get_valid_choice
        with patch('builtins.input', side_effect=['5', '2']):
            result = get_valid_choice("Choice: ", ("1", "2", "3"))
        self.assertEqual(result, "2")


if __name__ == "__main__":
    unittest.main()
