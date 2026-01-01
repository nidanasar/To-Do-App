"""Menu display and main application loop."""
from src.store.task_store import TaskStore
from src.services.task_service import TaskService
from src.cli.handlers import (
    handle_add,
    handle_view,
    handle_update,
    handle_delete,
    handle_toggle,
)


def display_menu() -> None:
    """Print menu header and options 1-6."""
    print("\n=== Todo App ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Complete")
    print("6. Exit")
    print()


def get_user_choice() -> int | None:
    """Read input, validate 1-6, return int or print error."""
    try:
        choice = int(input("Select option: "))
        if 1 <= choice <= 6:
            return choice
        print("Error: Invalid option. Please enter a number 1-6")
        return None
    except ValueError:
        print("Error: Invalid option. Please enter a number 1-6")
        return None


def main_loop() -> None:
    """Main application loop."""
    store = TaskStore()
    service = TaskService(store)

    while True:
        display_menu()
        choice = get_user_choice()

        if choice is None:
            continue

        if choice == 1:
            handle_add(service)
        elif choice == 2:
            handle_view(service)
        elif choice == 3:
            handle_update(service)
        elif choice == 4:
            handle_delete(service)
        elif choice == 5:
            handle_toggle(service)
        elif choice == 6:
            print("Goodbye!")
            break
