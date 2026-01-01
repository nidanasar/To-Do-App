"""CLI command handlers for todo operations."""
from src.services.task_service import TaskService


def handle_add(service: TaskService) -> None:
    """T041: Prompt for title/description, call service, print result."""
    title = input("Enter task title: ")
    description = input("Enter description (optional): ")
    result = service.add_task(title, description)
    print(result.message)


def handle_view(service: TaskService) -> None:
    """T046: Call service, format and print task list."""
    result = service.list_tasks()
    tasks = result.data

    if not tasks:
        print("No tasks found. Add a task to get started!")
        return

    print("\n=== Your Tasks ===")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} {task.id}. {task.title}")
        if task.description:
            print(f"    {task.description}")
    print()


def handle_update(service: TaskService) -> None:
    """T053: Prompt for ID and updates, call service, print result."""
    id_input = input("Enter task ID to update: ")

    try:
        task_id = int(id_input)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    # Get current task to show in prompt
    current = service._store.get(task_id)
    if current is None:
        print(f"Error: Task ID {task_id} not found")
        return

    title_prompt = f'Enter new title (press Enter to keep "{current.title}"): '
    title_input = input(title_prompt)
    title = title_input if title_input else None

    desc_prompt = "Enter new description (press Enter to keep current): "
    desc_input = input(desc_prompt)
    description = desc_input if desc_input else None

    result = service.update_task(task_id, title, description)
    print(result.message)


def handle_delete(service: TaskService) -> None:
    """T058: Prompt for ID, call service, print result."""
    id_input = input("Enter task ID to delete: ")

    try:
        task_id = int(id_input)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    result = service.delete_task(task_id)
    print(result.message)


def handle_toggle(service: TaskService) -> None:
    """T064: Prompt for ID, call service, print result."""
    id_input = input("Enter task ID to toggle: ")

    try:
        task_id = int(id_input)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    result = service.toggle_task(task_id)
    print(result.message)
