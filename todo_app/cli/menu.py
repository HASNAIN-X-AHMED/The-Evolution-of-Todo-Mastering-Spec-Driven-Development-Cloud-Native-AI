"""CLI interface for the Todo App menu system."""

from todo_app.services.task_service import TaskService, TaskNotFoundError


# Global task service instance
task_service = TaskService()


def get_non_empty_input(prompt: str) -> str:
    """
    Get non-empty input from user.

    Args:
        prompt: The prompt to display

    Returns:
        The user's input (stripped)

    Raises:
        ValueError: If input is empty
    """
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Error: Input cannot be empty. Please try again.")


def get_optional_input(prompt: str) -> str:
    """
    Get optional input from user (can be empty).

    Args:
        prompt: The prompt to display

    Returns:
        The user's input (stripped, may be empty)
    """
    return input(prompt).strip()


def get_task_id_input(prompt: str) -> int:
    """
    Get a valid task ID from user.

    Args:
        prompt: The prompt to display

    Returns:
        The task ID as an integer

    Raises:
        ValueError: If input is not a valid number
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if not user_input:
                raise ValueError("Task ID cannot be empty")
            task_id = int(user_input)
            if task_id <= 0:
                print("Error: Task ID must be a positive number.")
                continue
            return task_id
        except ValueError as e:
            if "cannot be empty" in str(e):
                print("Error: Task ID cannot be empty. Please enter a number.")
            else:
                print("Error: Invalid ID. Please enter a number.")


def get_valid_choice(prompt: str, valid_options: tuple) -> str:
    """
    Get a valid choice from user.

    Args:
        prompt: The prompt to display
        valid_options: Tuple of valid options (as strings)

    Returns:
        The user's validated choice
    """
    while True:
        user_input = input(prompt).strip()
        if user_input in valid_options:
            return user_input
        print(f"Invalid choice. Please enter a number between {valid_options[0]} and {valid_options[-1]}.")


def add_task() -> None:
    """Add a new task."""
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Enter task title: ")
    description = get_optional_input("Enter task description (optional, press Enter to skip): ")

    task = task_service.add_task(title, description)
    print(f"Task added successfully! Task ID: {task.id}")


def view_tasks() -> None:
    """View all tasks."""
    print("\n--- Tasks ---")
    tasks = task_service.get_all_tasks()

    if not tasks:
        print("No tasks in your list. Add a task to get started!")
    else:
        for task in tasks:
            print(task.to_display_string())

        # Summary
        total = len(tasks)
        complete = sum(1 for t in tasks if t.status == "complete")
        incomplete = total - complete
        print(f"\nTotal: {total} tasks ({complete} complete, {incomplete} incomplete)")


def update_task_cli() -> None:
    """Update an existing task."""
    print("\n--- Update Task ---")

    tasks = task_service.get_all_tasks()
    if not tasks:
        print("Error: No tasks exist. Add a task first.")
        return

    task_id = get_task_id_input("Enter task ID to update: ")

    try:
        task = task_service.get_task(task_id)
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")
        return

    # Ask what to update
    print("What would you like to update?")
    print("1. Title")
    print("2. Description")
    print("3. Both")
    choice = get_valid_choice("Enter choice (1-3): ", ("1", "2", "3"))

    new_title = None
    new_description = None

    if choice in ("1", "3"):
        new_title = get_non_empty_input("Enter new title: ")

    if choice in ("2", "3"):
        new_description = get_optional_input("Enter new description (or press Enter to keep current): ")
        if not new_description:
            new_description = None  # Keep current

    task_service.update_task(task_id, title=new_title, description=new_description)
    print(f"Task #{task_id} updated successfully")


def delete_task_cli() -> None:
    """Delete a task."""
    print("\n--- Delete Task ---")

    tasks = task_service.get_all_tasks()
    if not tasks:
        print("Error: No tasks exist. Add a task first.")
        return

    task_id = get_task_id_input("Enter task ID to delete: ")

    try:
        task_service.delete_task(task_id)
        print(f"Task #{task_id} deleted successfully")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def toggle_task_status_cli() -> None:
    """Toggle a task's completion status."""
    print("\n--- Mark Complete/Incomplete ---")

    tasks = task_service.get_all_tasks()
    if not tasks:
        print("Error: No tasks exist. Add a task first.")
        return

    task_id = get_task_id_input("Enter task ID to toggle: ")

    try:
        task = task_service.toggle_task_status(task_id)
        status_text = "complete" if task.status == "complete" else "incomplete"
        print(f"Task #{task_id} marked as {status_text}")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found")


def display_menu() -> None:
    """Display the main menu and handle user input."""
    print("\n" + "=" * 44)
    print("      Todo Manager")
    print("=" * 44)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print("=" * 44)


def run_application() -> None:
    """Run the main application loop."""
    print("Welcome to Todo Manager!")
    print("Your tasks will be saved in memory for this session only.")

    while True:
        display_menu()
        choice = get_valid_choice("Enter your choice (1-6): ", ("1", "2", "3", "4", "5", "6"))

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task_cli()
        elif choice == "4":
            delete_task_cli()
        elif choice == "5":
            toggle_task_status_cli()
        elif choice == "6":
            print("\nGoodbye! Your tasks will not be saved (in-memory only).")
            break

        print()  # Empty line for readability
