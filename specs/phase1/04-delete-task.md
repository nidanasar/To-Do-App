# Feature Specification: Delete Task

**Feature**: Delete Task
**Created**: 2026-01-01
**Status**: Draft
**Phase**: I (In-Memory Console Todo)
**Global Decisions**: See [00-global-decisions.md](./00-global-decisions.md)

## Overview

Allow users to permanently remove a task from the todo list. Deleted task IDs are never reused.

## User Scenarios & Testing

### User Story 1 - Delete Existing Task (Priority: P1)

As a user, I want to delete tasks I no longer need so I can keep my list clean.

**Why this priority**: Core functionality - users must be able to remove completed or irrelevant tasks.

**Independent Test**: Can be tested by creating a task, deleting it, then viewing the list to confirm removal.

**Acceptance Scenarios**:

1. **Given** task 1 exists with title "Buy groceries", **When** I select "Delete Task" and enter ID 1, **Then** I see "Success: Task 1 deleted" and the task is removed from the list.

2. **Given** tasks 1, 2, and 3 exist, **When** I delete task 2 and view the list, **Then** only tasks 1 and 3 are shown.

---

### User Story 2 - Confirm ID Not Reused (Priority: P1)

As a user, I want deleted task IDs to never be reused so I don't accidentally reference wrong tasks.

**Why this priority**: Critical for data integrity and preventing user confusion.

**Independent Test**: Can be tested by creating task 1, deleting it, creating a new task, and verifying it gets ID 2 (not 1).

**Acceptance Scenarios**:

1. **Given** I create task 1, delete it, and create a new task, **When** I view the list, **Then** the new task has ID 2, not ID 1.

---

### User Story 3 - Handle Invalid Task ID (Priority: P2)

As a user, I want clear feedback when I try to delete a non-existent task.

**Why this priority**: Essential for error handling.

**Independent Test**: Can be tested by attempting to delete a non-existent ID.

**Acceptance Scenarios**:

1. **Given** only task 1 exists, **When** I select "Delete Task" and enter ID 5, **Then** I see "Error: Task ID 5 not found".

2. **Given** I am prompted for ID, **When** I enter "abc", **Then** I see "Error: Invalid ID. Please enter a number."

---

### User Story 4 - Delete Already Deleted Task (Priority: P2)

As a user, I want feedback when trying to delete an already-deleted task.

**Why this priority**: Prevents confusion about operation success.

**Independent Test**: Can be tested by deleting a task twice.

**Acceptance Scenarios**:

1. **Given** task 1 was previously deleted, **When** I try to delete task 1 again, **Then** I see "Error: Task ID 1 not found".

---

### Edge Cases

- What happens when deleting from an empty list? → "Error: Task ID [X] not found"
- What happens when entering negative ID? → "Error: Invalid ID. Please enter a number."
- What happens when entering 0? → "Error: Task ID 0 not found"
- What happens when deleting the only task? → Task is deleted, list becomes empty

## Requirements

### Functional Requirements

- **FR-001**: System MUST prompt user for task ID to delete
- **FR-002**: System MUST validate that ID is a positive integer
- **FR-003**: System MUST validate that task with given ID exists
- **FR-004**: System MUST permanently remove the task from the list
- **FR-005**: System MUST NOT reuse deleted task IDs for new tasks
- **FR-006**: System MUST display success message with deleted task ID
- **FR-007**: System MUST return to main menu after deletion or error

### Key Entities

- **Task**: The entity being deleted. See data model in [00-global-decisions.md](./00-global-decisions.md).

## Inputs

| Input | Prompt | Validation | Error Message |
|-------|--------|------------|---------------|
| Task ID | `Enter task ID to delete:` | Positive integer, must exist | `Error: Invalid ID. Please enter a number.` or `Error: Task ID [X] not found` |

## Outputs

### Success Output
```
Success: Task [ID] deleted
```

### Error Outputs
```
Error: Invalid ID. Please enter a number.
Error: Task ID [X] not found
```

### Example Session
```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select option: 4
Enter task ID to delete: 2
Success: Task 2 deleted

=== Todo App ===
...
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can delete a task in under 10 seconds
- **SC-002**: 100% of deleted tasks are removed from the list
- **SC-003**: Deleted IDs are never reused in subsequent task creation
- **SC-004**: Invalid IDs produce appropriate error messages 100% of the time

## Non-Goals

The following are explicitly excluded from Phase I:

- Confirmation prompt before deletion
- Soft delete / trash / recycle bin
- Undo delete functionality
- Bulk delete
- Delete by criteria (e.g., all completed)
