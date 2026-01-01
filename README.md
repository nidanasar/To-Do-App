# Phase I: In-Memory Python Console Todo App

A simple command-line todo application built with Python 3.13+.

## Features

- Add tasks with title and optional description
- View all tasks with completion status
- Update task title and description
- Delete tasks
- Toggle task completion status

## Setup

```bash
# Install dependencies
uv sync --extra dev
```

## Run the App

```bash
uv run python -m src
```

## Run Tests

```bash
# All tests
uv run pytest tests/ -v

# Unit tests only
uv run pytest tests/unit/ -v

# Integration tests only
uv run pytest tests/integration/ -v
```

## Usage

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select option: 1
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread
Success: Task 1 created
```

## Project Structure

```
src/
├── __main__.py          # Entry point
├── models/
│   └── task.py          # Task dataclass
├── store/
│   └── task_store.py    # In-memory storage
├── services/
│   └── task_service.py  # Business logic
└── cli/
    ├── menu.py          # Menu and main loop
    └── handlers.py      # Command handlers

tests/
├── unit/                # Unit tests
└── integration/         # Integration tests
```
