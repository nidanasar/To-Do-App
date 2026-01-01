# Feature Specification: Toggle Complete

**Feature**: Toggle Complete (Mark Complete/Incomplete)
**Created**: 2026-01-01
**Status**: Draft
**Phase**: I (In-Memory Console Todo)
**Global Decisions**: See [00-global-decisions.md](./00-global-decisions.md)

## Overview

Allow users to toggle the completion status of a task. If a task is incomplete, it becomes complete; if complete, it becomes incomplete.

## User Scenarios & Testing

### User Story 1 - Mark Task as Complete (Priority: P1)

As a user, I want to mark a task as complete so I can track my progress.

**Why this priority**: Core functionality - the primary purpose of a todo app.

**Independent Test**: Can be tested by creating an incomplete task, toggling it, and viewing the list to confirm [x] status.

**Acceptance Scenarios**:

1. **Given** task 1 exists and is incomplete (completed=false), **When** I select "Toggle Complete" and enter ID 1, **Then** I see "Success: Task 1 marked as complete" and the task's completed status is true.

2. **Given** task 1 is now complete, **When** I view the list, **Then** task 1 shows `[x]` indicator.

---

### User Story 2 - Mark Task as Incomplete (Priority: P1)

As a user, I want to mark a completed task as incomplete so I can reopen tasks when needed.

**Why this priority**: Core functionality - users need to undo accidental completions or reopen tasks.

**Independent Test**: Can be tested by toggling a complete task and verifying it shows [ ] status.

**Acceptance Scenarios**:

1. **Given** task 1 exists and is complete (completed=true), **When** I select "Toggle Complete" and enter ID 1, **Then** I see "Success: Task 1 marked as incomplete" and the task's completed status is false.

2. **Given** task 1 is now incomplete, **When** I view the list, **Then** task 1 shows `[ ]` indicator.

---

### User Story 3 - Handle Invalid Task ID (Priority: P2)

As a user, I want clear feedback when I try to toggle a non-existent task.

**Why this priority**: Essential for error handling.

**Independent Test**: Can be tested by attempting to toggle a non-existent ID.

**Acceptance Scenarios**:

1. **Given** only task 1 exists, **When** I select "Toggle Complete" and enter ID 5, **Then** I see "Error: Task ID 5 not found".

2. **Given** I am prompted for ID, **When** I enter "abc", **Then** I see "Error: Invalid ID. Please enter a number."

---

### User Story 4 - Toggle Multiple Times (Priority: P2)

As a user, I want to toggle a task multiple times and have it switch states each time.

**Why this priority**: Validates toggle behavior is consistent.

**Independent Test**: Can be tested by toggling the same task 3 times and verifying alternating states.

**Acceptance Scenarios**:

1. **Given** task 1 is incomplete, **When** I toggle it 3 times, **Then** the states are: complete → incomplete → complete.

---

### Edge Cases

- What happens when entering negative ID? → "Error: Invalid ID. Please enter a number."
- What happens when entering 0? → "Error: Task ID 0 not found"
- What happens when toggling in empty list? → "Error: Task ID [X] not found"

## Requirements

### Functional Requirements

- **FR-001**: System MUST prompt user for task ID to toggle
- **FR-002**: System MUST validate that ID is a positive integer
- **FR-003**: System MUST validate that task with given ID exists
- **FR-004**: System MUST change completed status from false to true if currently false
- **FR-005**: System MUST change completed status from true to false if currently true
- **FR-006**: System MUST NOT modify any other task fields (id, title, description)
- **FR-007**: System MUST display success message indicating new status
- **FR-008**: System MUST return to main menu after toggle or error

### Key Entities

- **Task**: The entity being toggled. See data model in [00-global-decisions.md](./00-global-decisions.md).

## Inputs

| Input | Prompt | Validation | Error Message |
|-------|--------|------------|---------------|
| Task ID | `Enter task ID to toggle:` | Positive integer, must exist | `Error: Invalid ID. Please enter a number.` or `Error: Task ID [X] not found` |

## Outputs

### Success Output (marking complete)
```
Success: Task [ID] marked as complete
```

### Success Output (marking incomplete)
```
Success: Task [ID] marked as incomplete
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

Select option: 5
Enter task ID to toggle: 1
Success: Task 1 marked as complete

=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select option: 5
Enter task ID to toggle: 1
Success: Task 1 marked as incomplete

=== Todo App ===
...
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can toggle a task in under 5 seconds
- **SC-002**: 100% of toggles correctly invert the completion status
- **SC-003**: Toggle operation does not affect any other task fields
- **SC-004**: Invalid IDs produce appropriate error messages 100% of the time

## Non-Goals

The following are explicitly excluded from Phase I:

- Bulk toggle (mark all complete/incomplete)
- Toggle with confirmation
- Completion timestamps
- Completion notes or comments
- Toggle by criteria
