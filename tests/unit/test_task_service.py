"""Unit tests for TaskService."""
import pytest
from src.store.task_store import TaskStore
from src.services.task_service import TaskService


# ============ Add Task Tests (US1) ============

def test_add_validates_empty_title():
    """T035: Empty title → error."""
    store = TaskStore()
    service = TaskService(store)
    result = service.add_task("")
    assert result.success is False
    assert "Title cannot be empty" in result.message


def test_add_validates_whitespace_title():
    """T036: Whitespace title → error."""
    store = TaskStore()
    service = TaskService(store)
    result = service.add_task("   ")
    assert result.success is False
    assert "Title cannot be empty" in result.message


def test_add_validates_title_length():
    """T037: >100 chars → error."""
    store = TaskStore()
    service = TaskService(store)
    long_title = "a" * 101
    result = service.add_task(long_title)
    assert result.success is False
    assert "100 characters or less" in result.message


def test_add_validates_description_length():
    """T038: >500 chars → error."""
    store = TaskStore()
    service = TaskService(store)
    long_desc = "a" * 501
    result = service.add_task("Valid title", long_desc)
    assert result.success is False
    assert "500 characters or less" in result.message


def test_add_success_message():
    """T039: Verify 'Success: Task N created'."""
    store = TaskStore()
    service = TaskService(store)
    result = service.add_task("Test task")
    assert result.success is True
    assert "Success: Task 1 created" in result.message


# ============ List Tasks Tests (US2) ============

def test_list_returns_all_tasks():
    """T043: Returns all tasks."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Task 1")
    service.add_task("Task 2")
    result = service.list_tasks()
    assert result.success is True
    assert len(result.data) == 2


def test_list_returns_empty_result():
    """T044: Empty store returns empty list."""
    store = TaskStore()
    service = TaskService(store)
    result = service.list_tasks()
    assert result.success is True
    assert result.data == []


# ============ Update Task Tests (US3) ============

def test_update_validates_task_exists():
    """T048: Missing ID → error."""
    store = TaskStore()
    service = TaskService(store)
    result = service.update_task(999, title="New")
    assert result.success is False
    assert "not found" in result.message


def test_update_validates_title_if_provided():
    """T049: Empty title when provided → error."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Original")
    result = service.update_task(1, title="   ")
    assert result.success is False
    assert "Title cannot be empty" in result.message


def test_update_keeps_existing_on_none():
    """T050: None values preserve existing."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Original", "Orig desc")
    result = service.update_task(1, title=None, description=None)
    assert result.success is True
    task = store.get(1)
    assert task.title == "Original"
    assert task.description == "Orig desc"


def test_update_success_message():
    """T051: Verify success message."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Original")
    result = service.update_task(1, title="Updated")
    assert result.success is True
    assert "Success: Task 1 updated" in result.message


# ============ Delete Task Tests (US4) ============

def test_delete_validates_task_exists():
    """T055: Missing ID → error."""
    store = TaskStore()
    service = TaskService(store)
    result = service.delete_task(999)
    assert result.success is False
    assert "not found" in result.message


def test_delete_success_message():
    """T056: Verify success message."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("To delete")
    result = service.delete_task(1)
    assert result.success is True
    assert "Success: Task 1 deleted" in result.message


# ============ Toggle Task Tests (US5) ============

def test_toggle_validates_task_exists():
    """T060: Missing ID → error."""
    store = TaskStore()
    service = TaskService(store)
    result = service.toggle_task(999)
    assert result.success is False
    assert "not found" in result.message


def test_toggle_message_complete():
    """T061: 'Success: Task N marked as complete'."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Toggle test")
    result = service.toggle_task(1)
    assert result.success is True
    assert "marked as complete" in result.message


def test_toggle_message_incomplete():
    """T062: 'Success: Task N marked as incomplete'."""
    store = TaskStore()
    service = TaskService(store)
    service.add_task("Toggle test")
    service.toggle_task(1)  # Now complete
    result = service.toggle_task(1)  # Now incomplete
    assert result.success is True
    assert "marked as incomplete" in result.message
