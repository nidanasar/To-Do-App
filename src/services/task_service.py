from dataclasses import dataclass

from src.models.task import Task
from src.store.task_store import TaskStore


@dataclass
class ServiceResult:
    """Result of a service operation."""
    success: bool
    message: str
    data: Task | list[Task] | None = None


class TaskService:
    """Business logic and validation for task operations."""

    def __init__(self, store: TaskStore) -> None:
        self._store = store

    def add_task(self, title: str, description: str = "") -> ServiceResult:
        """Validate and add task. Returns result with success/error message."""
        # Validate title
        stripped_title = title.strip()
        if not stripped_title:
            return ServiceResult(
                success=False,
                message="Error: Title cannot be empty"
            )
        if len(stripped_title) > 100:
            return ServiceResult(
                success=False,
                message="Error: Title must be 100 characters or less"
            )

        # Validate description
        if len(description) > 500:
            return ServiceResult(
                success=False,
                message="Error: Description must be 500 characters or less"
            )

        # Create task
        task = self._store.create(stripped_title, description)
        return ServiceResult(
            success=True,
            message=f"Success: Task {task.id} created",
            data=task
        )

    def list_tasks(self) -> ServiceResult:
        """Get all tasks. Returns result with task list."""
        tasks = self._store.get_all()
        return ServiceResult(
            success=True,
            message="Tasks retrieved successfully",
            data=tasks
        )

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> ServiceResult:
        """Validate and update task. Returns result with success/error message."""
        # Check task exists
        existing = self._store.get(task_id)
        if existing is None:
            return ServiceResult(
                success=False,
                message=f"Error: Task ID {task_id} not found"
            )

        # Validate title if provided
        if title is not None:
            stripped_title = title.strip()
            if not stripped_title:
                return ServiceResult(
                    success=False,
                    message="Error: Title cannot be empty"
                )
            if len(stripped_title) > 100:
                return ServiceResult(
                    success=False,
                    message="Error: Title must be 100 characters or less"
                )
            title = stripped_title

        # Validate description if provided
        if description is not None and len(description) > 500:
            return ServiceResult(
                success=False,
                message="Error: Description must be 500 characters or less"
            )

        # Update task
        task = self._store.update(task_id, title, description)
        return ServiceResult(
            success=True,
            message=f"Success: Task {task_id} updated",
            data=task
        )

    def delete_task(self, task_id: int) -> ServiceResult:
        """Delete task. Returns result with success/error message."""
        deleted = self._store.delete(task_id)
        if deleted:
            return ServiceResult(
                success=True,
                message=f"Success: Task {task_id} deleted"
            )
        return ServiceResult(
            success=False,
            message=f"Error: Task ID {task_id} not found"
        )

    def toggle_task(self, task_id: int) -> ServiceResult:
        """Toggle task completion. Returns result with success/error message."""
        task = self._store.toggle_complete(task_id)
        if task is None:
            return ServiceResult(
                success=False,
                message=f"Error: Task ID {task_id} not found"
            )

        status = "complete" if task.completed else "incomplete"
        return ServiceResult(
            success=True,
            message=f"Success: Task {task_id} marked as {status}",
            data=task
        )
