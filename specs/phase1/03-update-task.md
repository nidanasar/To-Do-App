# Feature Specification: Update Task

**Feature**: Update Task
**Created**: 2026-01-01
**Status**: Draft
**Phase**: I (In-Memory Console Todo)
**Global Decisions**: See [00-global-decisions.md](./00-global-decisions.md)

## Overview

Allow users to modify the title and/or description of an existing task. The task ID and completion status remain unchanged.

## User Scenarios & Testing

### User Story 1 - Update Task Title (Priority: P1)

As a user, I want to update a task's title so I can fix typos or clarify the task.

**Why this priority**: Core functionality - users frequently need to correct or refine task titles.

**Independent Test**: Can be tested by creating a task, updating its title, then viewing the list to confirm the change.

**Acceptance Scenarios**:

1. **Given** task 1 exists with title "Buy grocries", **When** I select "Update Task", enter ID 1, enter new title "Buy groceries", and press Enter to keep description, **Then** I see "Success: Task 1 updated" and the title is changed.

2. **Given** task 1 exists, **When** I update its title and view the list, **Then** the new title is displayed.

---

### User Story 2 - Update Task Description (Priority: P1)

As a user, I want to update a task's description so I can add or modify details.

**Why this priority**: Core functionality - descriptions often need refinement.

**Independent Test**: Can be tested by creating a task, updating its description, then viewing to confirm.

**Acceptance Scenarios**:

1. **Given** task 1 exists with no description, **When** I select "Update Task", enter ID 1, press Enter to keep title, and enter "Need to buy by Friday", **Then** the description is added.

2. **Given** task 1 has description "Old details", **When** I update description to "New details", **Then** the description is replaced.

---

### User Story 3 - Keep Existing Values (Priority: P2)

As a user, I want to press Enter to keep existing values so I can quickly update just one field.

**Why this priority**: Important for efficiency but not blocking core functionality.

**Independent Test**: Can be tested by updating only the title (pressing Enter for description) and verifying description is unchanged.

**Acceptance Scenarios**:

1. **Given** task 1 has title "Buy groceries" and description "Milk, eggs", **When** I press Enter for both title and description prompts, **Then** I see "Success: Task 1 updated" and both values remain unchanged.

---

### User Story 4 - Handle Invalid Task ID (Priority: P2)

As a user, I want clear feedback when I enter an invalid task ID so I can correct my input.

**Why this priority**: Essential for error handling and usability.

**Independent Test**: Can be tested by entering a non-existent ID and verifying error message.

**Acceptance Scenarios**:

1. **Given** only tasks 1 and 3 exist, **When** I select "Update Task" and enter ID 2, **Then** I see "Error: Task ID 2 not found".

2. **Given** the task list is empty, **When** I select "Update Task" and enter ID 1, **Then** I see "Error: Task ID 1 not found".

3. **Given** I am prompted for ID, **When** I enter "abc", **Then** I see "Error: Invalid ID. Please enter a number."

---

### Edge Cases

- What happens when user enters negative ID? → "Error: Invalid ID. Please enter a number."
- What happens when user enters 0? → "Error: Task ID 0 not found"
- What happens when user clears description (enters single space then backspace)? → Description becomes empty string
- What happens when new title is same as old? → Success (no-op is valid)

## Requirements

### Functional Requirements

- **FR-001**: System MUST prompt user for task ID to update
- **FR-002**: System MUST validate that ID is a positive integer
- **FR-003**: System MUST validate that task with given ID exists
- **FR-004**: System MUST display current title and prompt for new title
- **FR-005**: System MUST allow user to press Enter to keep current title
- **FR-006**: System MUST validate new title if provided (same rules as Add Task)
- **FR-007**: System MUST display current description and prompt for new description
- **FR-008**: System MUST allow user to press Enter to keep current description
- **FR-009**: System MUST validate new description if provided (same rules as Add Task)
- **FR-010**: System MUST NOT modify task ID or completion status
- **FR-011**: System MUST display success message upon update
- **FR-012**: System MUST return to main menu after update or error

### Key Entities

- **Task**: The entity being modified. See data model in [00-global-decisions.md](./00-global-decisions.md).

## Inputs

| Input | Prompt | Validation | Error Message |
|-------|--------|------------|---------------|
| Task ID | `Enter task ID to update:` | Positive integer, must exist | `Error: Invalid ID. Please enter a number.` or `Error: Task ID [X] not found` |
| New Title | `Enter new title (press Enter to keep "[current]"):` | Non-empty if provided, 1-100 chars | `Error: Title cannot be empty` or `Error: Title must be 100 characters or less` |
| New Description | `Enter new description (press Enter to keep current):` | 0-500 chars | `Error: Description must be 500 characters or less` |

## Outputs

### Success Output
```
Success: Task [ID] updated
```

### Error Outputs
```
Error: Invalid ID. Please enter a number.
Error: Task ID [X] not found
Error: Title cannot be empty
Error: Title must be 100 characters or less
Error: Description must be 500 characters or less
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

Select option: 3
Enter task ID to update: 1
Enter new title (press Enter to keep "Buy grocries"): Buy groceries
Enter new description (press Enter to keep current):
Success: Task 1 updated

=== Todo App ===
...
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can update a task in under 30 seconds
- **SC-002**: 100% of valid updates are applied correctly
- **SC-003**: Pressing Enter preserves existing values 100% of the time
- **SC-004**: Invalid IDs produce appropriate error messages 100% of the time

## Non-Goals

The following are explicitly excluded from Phase I:

- Updating completion status (use Toggle Complete instead)
- Updating task ID (IDs are immutable)
- Bulk updates
- Undo/redo for updates
- Update history tracking
