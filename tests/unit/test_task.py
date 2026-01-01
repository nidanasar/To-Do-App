"""Unit tests for Task model."""
import pytest
from src.models.task import Task


def test_task_creation_defaults():
    """T021: Verify completed=False by default."""
    task = Task(id=1, title="Test task")
    assert task.completed is False


def test_task_fields():
    """T022: Verify all fields accessible."""
    task = Task(id=1, title="Test", description="Desc", completed=True)
    assert task.id == 1
    assert task.title == "Test"
    assert task.description == "Desc"
    assert task.completed is True
