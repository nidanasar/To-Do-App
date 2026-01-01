# Phase I Global Spec Decisions

**Created**: 2026-01-01
**Status**: Approved
**Applies to**: All Phase I feature specs

## CLI Interaction Style

**Decision**: Menu-driven interface

The application presents a numbered menu of available actions. Users select actions by entering the corresponding number.

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select option:
```

**Rationale**: Menu-driven is simpler for Phase I, requires no command memorization, and provides clear guidance to users.

## Task Data Model

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | integer | Yes | Unique identifier, auto-assigned |
| `title` | string | Yes | Task title (1-100 characters, non-empty) |
| `description` | string | No | Optional details (0-500 characters) |
| `completed` | boolean | Yes | Completion status (default: false) |

## ID Strategy

- IDs are positive integers starting at 1
- IDs are assigned sequentially (1, 2, 3, ...)
- IDs are monotonically increasing (never reused after deletion)
- ID counter persists within a single runtime session
- Example: If tasks 1, 2, 3 exist and task 2 is deleted, next task gets ID 4

## Standard Error Message Format

All error messages follow this format:
```
Error: [Specific error description]
```

Examples:
- `Error: Task ID 5 not found`
- `Error: Title cannot be empty`
- `Error: Invalid option. Please enter a number 1-6`

## Standard Success Message Format

All success messages follow this format:
```
Success: [Action description]
```

Examples:
- `Success: Task 1 created`
- `Success: Task 3 deleted`
- `Success: Task 2 marked as complete`

## Input Validation Rules

1. **Title validation**:
   - Must not be empty or whitespace-only
   - Must be 1-100 characters after trimming
   - Multi-word titles are allowed

2. **Description validation**:
   - Optional (empty string allowed)
   - Maximum 500 characters if provided

3. **ID validation**:
   - Must be a positive integer
   - Must reference an existing task

4. **Menu option validation**:
   - Must be a number within the valid range (1-6)

## Exit Behavior

- Option 6 exits the application
- Exit message: `Goodbye!`
- Exit code: 0 (success)
