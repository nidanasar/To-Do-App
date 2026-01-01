"""Integration tests for CLI."""
import pytest
from unittest.mock import patch
from io import StringIO

from src.store.task_store import TaskStore
from src.services.task_service import TaskService
from src.cli.handlers import handle_add, handle_view, handle_delete, handle_toggle
from src.cli.menu import get_user_choice


def test_add_and_view_task():
    """T070: Add task, view shows it."""
    store = TaskStore()
    service = TaskService(store)

    with patch('builtins.input', side_effect=["Buy groceries", "Milk and eggs"]):
        with patch('sys.stdout', new=StringIO()) as output:
            handle_add(service)
            assert "Success: Task 1 created" in output.getvalue()

    with patch('sys.stdout', new=StringIO()) as output:
        handle_view(service)
        out = output.getvalue()
        assert "Buy groceries" in out
        assert "Milk and eggs" in out


def test_update_task():
    """T071: Add, update, view shows changes."""
    store = TaskStore()
    service = TaskService(store)

    # Add task
    with patch('builtins.input', side_effect=["Original", ""]):
        handle_add(service)

    # Update task
    from src.cli.handlers import handle_update
    with patch('builtins.input', side_effect=["1", "Updated title", "New desc"]):
        with patch('sys.stdout', new=StringIO()) as output:
            handle_update(service)
            assert "Success: Task 1 updated" in output.getvalue()

    # Verify
    task = store.get(1)
    assert task.title == "Updated title"
    assert task.description == "New desc"


def test_delete_task():
    """T072: Add, delete, view shows empty."""
    store = TaskStore()
    service = TaskService(store)

    with patch('builtins.input', side_effect=["Test task", ""]):
        handle_add(service)

    with patch('builtins.input', return_value="1"):
        with patch('sys.stdout', new=StringIO()) as output:
            handle_delete(service)
            assert "Success: Task 1 deleted" in output.getvalue()

    with patch('sys.stdout', new=StringIO()) as output:
        handle_view(service)
        assert "No tasks found" in output.getvalue()


def test_toggle_task():
    """T073: Add, toggle, view shows [x]."""
    store = TaskStore()
    service = TaskService(store)

    with patch('builtins.input', side_effect=["Toggle test", ""]):
        handle_add(service)

    with patch('builtins.input', return_value="1"):
        with patch('sys.stdout', new=StringIO()) as output:
            handle_toggle(service)
            assert "marked as complete" in output.getvalue()

    with patch('sys.stdout', new=StringIO()) as output:
        handle_view(service)
        assert "[x]" in output.getvalue()


def test_invalid_menu_option():
    """T074: Enter 9, see error message."""
    with patch('builtins.input', return_value="9"):
        with patch('sys.stdout', new=StringIO()) as output:
            result = get_user_choice()
            assert result is None
            assert "Invalid option" in output.getvalue()


def test_exit_option():
    """T075: Enter 6, app exits cleanly."""
    from src.cli.menu import main_loop
    with patch('builtins.input', return_value="6"):
        with patch('sys.stdout', new=StringIO()) as output:
            main_loop()
            assert "Goodbye!" in output.getvalue()
