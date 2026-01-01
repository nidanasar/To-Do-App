from src.models.task import Task


class TaskStore:
    """In-memory storage for tasks with sequential ID generation."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create(self, title: str, description: str = "") -> Task:
        """Create task with auto-assigned ID. Returns created task."""
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task | None:
        """Get task by ID. Returns None if not found."""
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Get all tasks ordered by ID ascending."""
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task | None:
        """Update task fields. Returns updated task or None if not found."""
        task = self._tasks.get(task_id)
        if task is None:
            return None
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete task. Returns True if deleted, False if not found."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle completed status. Returns updated task or None if not found."""
        task = self._tasks.get(task_id)
        if task is None:
            return None
        task.completed = not task.completed
        return task
