from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo task."""
    id: int
    title: str
    description: str = ""
    completed: bool = False
