"""Unit tests for TaskStore."""
import pytest
from src.store.task_store import TaskStore


def test_create_assigns_sequential_ids():
    """T023: IDs are 1, 2, 3..."""
    store = TaskStore()
    task1 = store.create("Task 1")
    task2 = store.create("Task 2")
    task3 = store.create("Task 3")
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3


def test_create_never_reuses_deleted_ids():
    """T024: Delete task 2, next is 4 not 2."""
    store = TaskStore()
    store.create("Task 1")
    store.create("Task 2")
    store.create("Task 3")
    store.delete(2)
    task4 = store.create("Task 4")
    assert task4.id == 4


def test_get_returns_task():
    """T025: Existing ID returns task."""
    store = TaskStore()
    created = store.create("Test task")
    retrieved = store.get(created.id)
    assert retrieved is not None
    assert retrieved.id == created.id
    assert retrieved.title == "Test task"


def test_get_returns_none_for_missing():
    """T026: Missing ID returns None."""
    store = TaskStore()
    result = store.get(999)
    assert result is None


def test_get_all_returns_empty_list():
    """T027: Empty store returns []."""
    store = TaskStore()
    result = store.get_all()
    assert result == []


def test_get_all_returns_ordered_by_id():
    """T028: Tasks returned in ID order."""
    store = TaskStore()
    store.create("Task 3")
    store.create("Task 1")
    store.create("Task 2")
    tasks = store.get_all()
    assert [t.id for t in tasks] == [1, 2, 3]


def test_update_modifies_fields():
    """T029: Title/description updated."""
    store = TaskStore()
    task = store.create("Original", "Old desc")
    updated = store.update(task.id, title="Updated", description="New desc")
    assert updated is not None
    assert updated.title == "Updated"
    assert updated.description == "New desc"


def test_update_returns_none_for_missing():
    """T030: Missing ID returns None."""
    store = TaskStore()
    result = store.update(999, title="New")
    assert result is None


def test_delete_removes_task():
    """T031: Task no longer in store."""
    store = TaskStore()
    task = store.create("To delete")
    assert store.delete(task.id) is True
    assert store.get(task.id) is None


def test_delete_returns_false_for_missing():
    """T032: Missing ID returns False."""
    store = TaskStore()
    result = store.delete(999)
    assert result is False


def test_toggle_flips_completed():
    """T033: false→true, true→false."""
    store = TaskStore()
    task = store.create("Toggle test")
    assert task.completed is False

    toggled = store.toggle_complete(task.id)
    assert toggled is not None
    assert toggled.completed is True

    toggled_again = store.toggle_complete(task.id)
    assert toggled_again is not None
    assert toggled_again.completed is False
