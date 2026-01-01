# Implementation Plan: Phase I In-Memory Python Console Todo

**Branch**: `master` | **Date**: 2026-01-01 | **Spec**: [specs/phase1/](./specs/phase1/)
**Input**: Feature specifications from `specs/phase1/*.md`

## Summary

A Python console application providing CRUD operations for tasks stored in-memory. The architecture follows a three-layer pattern: CLI (menu presentation and input handling) → Service (business logic and validation) → Store (in-memory data persistence). All operations use sequential integer IDs that are never reused.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (stdlib only for Phase I)
**Storage**: In-memory dictionary (data resets on exit)
**Testing**: pytest
**Target Platform**: Console/CLI (cross-platform)
**Project Type**: Single project
**Performance Goals**: Instant response (<100ms) for all operations
**Constraints**: In-memory only, no persistence, no external dependencies
**Scale/Scope**: Single user, single session, <1000 tasks

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Implementation Only | ✅ PASS | All 5 features have specs in `specs/phase1/` |
| II. No Manual Implementation Coding | ✅ PASS | Plan precedes implementation |
| III. Phase Gating | ✅ PASS | No persistence/web/auth/AI/k8s in scope |
| IV. Single Source of Truth | ✅ PASS | Constitution → Specs → Plan → Tasks → Code |

**Gate Result**: PASS — proceed to planning.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         CLI Layer                           │
│  (menu display, input parsing, output formatting)           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                       Service Layer                         │
│  (validation, business rules, operation orchestration)      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        Store Layer                          │
│  (in-memory dict, ID generation, CRUD operations)          │
└─────────────────────────────────────────────────────────────┘
```

## Project Structure

### Documentation (this feature)

```text
specs/phase1/
├── 00-global-decisions.md   # CLI style, data model, ID strategy
├── 01-add-task.md           # Add task spec
├── 02-view-list.md          # View list spec
├── 03-update-task.md        # Update task spec
├── 04-delete-task.md        # Delete task spec
├── 05-toggle-complete.md    # Toggle complete spec
├── checklists/
│   └── requirements.md      # Spec quality checklist
├── plan.md                  # This file
├── research.md              # Phase 0 output
├── data-model.md            # Phase 1 output
└── tasks.md                 # Phase 2 output (via /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── __main__.py              # Entry point: python -m src
├── models/
│   ├── __init__.py
│   └── task.py              # Task dataclass
├── store/
│   ├── __init__.py
│   └── task_store.py        # In-memory store with ID generator
├── services/
│   ├── __init__.py
│   └── task_service.py      # Business logic, validation
└── cli/
    ├── __init__.py
    ├── menu.py              # Menu display and loop
    └── handlers.py          # Individual command handlers

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py         # Task model tests
│   ├── test_task_store.py   # Store layer tests
│   └── test_task_service.py # Service layer tests
└── integration/
    ├── __init__.py
    └── test_cli.py          # End-to-end CLI tests
```

**Structure Decision**: Single project with layered architecture. No web/frontend needed per Phase I scope.

## Modules + Responsibilities

### `src/models/task.py`
- Task dataclass with fields: `id`, `title`, `description`, `completed`
- No behavior, pure data container

### `src/store/task_store.py`
- In-memory dictionary storage: `Dict[int, Task]`
- ID counter (starts at 1, never decrements)
- CRUD operations: `create`, `get`, `get_all`, `update`, `delete`
- No validation (delegated to service)

### `src/services/task_service.py`
- Input validation (title length, description length)
- Business rule enforcement (ID exists, title non-empty)
- Error message generation
- Orchestrates store operations

### `src/cli/menu.py`
- Display main menu
- Read user option
- Main loop (exit on option 6)

### `src/cli/handlers.py`
- `handle_add()`: prompt for title/description, call service
- `handle_view()`: call service, format output
- `handle_update()`: prompt for ID and new values, call service
- `handle_delete()`: prompt for ID, call service
- `handle_toggle()`: prompt for ID, call service

## Interfaces

### Store Layer (`task_store.py`)

```python
@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool

class TaskStore:
    def __init__(self) -> None: ...

    def create(self, title: str, description: str = "") -> Task:
        """Create task with auto-assigned ID. Returns created task."""

    def get(self, task_id: int) -> Task | None:
        """Get task by ID. Returns None if not found."""

    def get_all(self) -> list[Task]:
        """Get all tasks ordered by ID ascending."""

    def update(self, task_id: int, title: str | None = None,
               description: str | None = None) -> Task | None:
        """Update task fields. Returns updated task or None if not found."""

    def delete(self, task_id: int) -> bool:
        """Delete task. Returns True if deleted, False if not found."""

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle completed status. Returns updated task or None if not found."""
```

### Service Layer (`task_service.py`)

```python
@dataclass
class ServiceResult:
    success: bool
    message: str
    data: Task | list[Task] | None = None

class TaskService:
    def __init__(self, store: TaskStore) -> None: ...

    def add_task(self, title: str, description: str = "") -> ServiceResult:
        """Validate and add task. Returns result with success/error message."""

    def list_tasks(self) -> ServiceResult:
        """Get all tasks. Returns result with task list."""

    def update_task(self, task_id: int, title: str | None = None,
                    description: str | None = None) -> ServiceResult:
        """Validate and update task. Returns result with success/error message."""

    def delete_task(self, task_id: int) -> ServiceResult:
        """Delete task. Returns result with success/error message."""

    def toggle_task(self, task_id: int) -> ServiceResult:
        """Toggle task completion. Returns result with success/error message."""
```

### CLI Layer (`handlers.py`)

```python
def handle_add(service: TaskService) -> None:
    """Prompt for title/description, call service, print result."""

def handle_view(service: TaskService) -> None:
    """Call service, format and print task list."""

def handle_update(service: TaskService) -> None:
    """Prompt for ID and updates, call service, print result."""

def handle_delete(service: TaskService) -> None:
    """Prompt for ID, call service, print result."""

def handle_toggle(service: TaskService) -> None:
    """Prompt for ID, call service, print result."""
```

### Error Handling Approach

- Store layer: Returns `None` or `False` for not-found cases
- Service layer: Returns `ServiceResult` with `success=False` and error message
- CLI layer: Prints error message from `ServiceResult.message`
- All errors follow format: `Error: [description]`
- All successes follow format: `Success: [description]`

### ID Strategy Implementation

- Store maintains `_next_id: int` initialized to 1
- On `create()`: assign `_next_id`, then increment `_next_id`
- On `delete()`: do NOT decrement `_next_id`
- Result: IDs 1, 2, 3... never reused even after deletion

## Feature Mapping

| User Action | Menu Option | Service Method | Store Method(s) |
|-------------|-------------|----------------|-----------------|
| Add Task | 1 | `add_task(title, desc)` | `create(title, desc)` |
| View Tasks | 2 | `list_tasks()` | `get_all()` |
| Update Task | 3 | `update_task(id, title, desc)` | `get(id)`, `update(id, ...)` |
| Delete Task | 4 | `delete_task(id)` | `delete(id)` |
| Toggle Complete | 5 | `toggle_task(id)` | `toggle_complete(id)` |
| Exit | 6 | N/A | N/A |

## Tests

### Unit Tests (aligned to acceptance criteria)

**`test_task.py`**:
- `test_task_creation_defaults`: completed=False by default
- `test_task_fields`: all fields accessible

**`test_task_store.py`**:
- `test_create_assigns_sequential_ids`: IDs are 1, 2, 3...
- `test_create_never_reuses_deleted_ids`: delete task 2, next is 4 not 2
- `test_get_returns_task`: existing ID returns task
- `test_get_returns_none_for_missing`: missing ID returns None
- `test_get_all_returns_empty_list`: empty store returns []
- `test_get_all_returns_ordered_by_id`: tasks returned in ID order
- `test_update_modifies_fields`: title/description updated
- `test_update_returns_none_for_missing`: missing ID returns None
- `test_delete_removes_task`: task no longer in store
- `test_delete_returns_false_for_missing`: missing ID returns False
- `test_toggle_flips_completed`: false→true, true→false

**`test_task_service.py`**:
- `test_add_validates_empty_title`: empty title → error
- `test_add_validates_whitespace_title`: whitespace → error
- `test_add_validates_title_length`: >100 chars → error
- `test_add_validates_description_length`: >500 chars → error
- `test_add_success_message`: "Success: Task N created"
- `test_update_validates_task_exists`: missing ID → error
- `test_update_keeps_existing_on_none`: None values preserve existing
- `test_delete_validates_task_exists`: missing ID → error
- `test_toggle_validates_task_exists`: missing ID → error
- `test_toggle_message_complete`: "Success: Task N marked as complete"
- `test_toggle_message_incomplete`: "Success: Task N marked as incomplete"

### Integration Tests

**`test_cli.py`**:
- `test_add_and_view_task`: add task, view shows it
- `test_update_task`: add, update, view shows changes
- `test_delete_task`: add, delete, view shows empty
- `test_toggle_task`: add, toggle, view shows [x]
- `test_invalid_menu_option`: enter 9, see error message
- `test_exit_option`: enter 6, app exits cleanly

## Open Questions/Risks

None — specs are complete and unambiguous for Phase I scope.

## Complexity Tracking

No Constitution violations. Single-project structure with minimal layers is the simplest viable design for the requirements.
