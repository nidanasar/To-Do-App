# Feature Specification: Add Task

**Feature**: Add Task
**Created**: 2026-01-01
**Status**: Draft
**Phase**: I (In-Memory Console Todo)
**Global Decisions**: See [00-global-decisions.md](./00-global-decisions.md)

## Overview

Allow users to create new tasks in the todo list. Each task receives a unique ID and is stored in memory for the duration of the application session.

## User Scenarios & Testing

### User Story 1 - Create Task with Title Only (Priority: P1)

As a user, I want to quickly add a task with just a title so I can capture my todos without delay.

**Why this priority**: Core functionality - users must be able to add tasks for the app to have any value.

**Independent Test**: Can be fully tested by selecting "Add Task", entering a title, skipping description, and verifying the task appears in the list.

**Acceptance Scenarios**:

1. **Given** the app is running with an empty task list, **When** I select "Add Task" and enter "Buy groceries" as the title and press Enter for empty description, **Then** I see "Success: Task 1 created" and the task is stored with id=1, title="Buy groceries", description="", completed=false.

2. **Given** the app has one task with id=1, **When** I add another task with title "Call mom", **Then** I see "Success: Task 2 created" and the new task has id=2.

---

### User Story 2 - Create Task with Title and Description (Priority: P1)

As a user, I want to add a task with both title and description so I can include additional context.

**Why this priority**: Core functionality - descriptions provide essential context for complex tasks.

**Independent Test**: Can be tested by adding a task with both title and description, then viewing the task to confirm both fields are stored.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** I select "Add Task", enter "Finish report" as title and "Q4 financial summary due Friday" as description, **Then** I see "Success: Task 1 created" and the task is stored with both fields.

---

### User Story 3 - Handle Invalid Input (Priority: P2)

As a user, I want clear error messages when I enter invalid input so I can correct my mistakes.

**Why this priority**: Essential for usability - users need guidance when input is rejected.

**Independent Test**: Can be tested by attempting to add a task with empty title and verifying error message appears.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** I select "Add Task" and enter an empty title (just press Enter), **Then** I see "Error: Title cannot be empty" and I am prompted to enter the title again.

2. **Given** the app is running, **When** I select "Add Task" and enter a title with only whitespace, **Then** I see "Error: Title cannot be empty".

---

### Edge Cases

- What happens when title is exactly 100 characters? → Accepted (boundary valid)
- What happens when title is 101 characters? → "Error: Title must be 100 characters or less"
- What happens when description is exactly 500 characters? → Accepted
- What happens when description is 501 characters? → "Error: Description must be 500 characters or less"
- What happens when user enters special characters in title? → Accepted (all printable characters allowed)

## Requirements

### Functional Requirements

- **FR-001**: System MUST prompt user for task title after selecting "Add Task"
- **FR-002**: System MUST prompt user for task description after title is entered
- **FR-003**: System MUST validate that title is non-empty after trimming whitespace
- **FR-004**: System MUST validate that title is 100 characters or less
- **FR-005**: System MUST allow empty description (user can press Enter to skip)
- **FR-006**: System MUST validate that description is 500 characters or less if provided
- **FR-007**: System MUST assign a unique, sequential integer ID to each new task
- **FR-008**: System MUST set completed status to false for new tasks
- **FR-009**: System MUST display success message with task ID upon creation
- **FR-010**: System MUST return to main menu after successful task creation
- **FR-011**: System MUST allow retry on validation failure (re-prompt for input)

### Key Entities

- **Task**: The core entity being created. See data model in [00-global-decisions.md](./00-global-decisions.md).

## Inputs

| Input | Prompt | Validation | Error Message |
|-------|--------|------------|---------------|
| Title | `Enter task title:` | Non-empty, 1-100 chars | `Error: Title cannot be empty` or `Error: Title must be 100 characters or less` |
| Description | `Enter description (optional):` | 0-500 chars | `Error: Description must be 500 characters or less` |

## Outputs

### Success Output
```
Success: Task [ID] created
```

### Error Outputs
```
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

Select option: 1
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread
Success: Task 1 created

=== Todo App ===
...
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can create a task in under 30 seconds
- **SC-002**: 100% of valid inputs result in successful task creation
- **SC-003**: 100% of invalid inputs display appropriate error messages
- **SC-004**: Task IDs are always unique and sequential within a session

## Non-Goals

The following are explicitly excluded from Phase I:

- File or database persistence (tasks are in-memory only)
- Due dates or deadlines
- Task priorities or tags
- Task categories or projects
- Bulk task creation
- Import from external sources
- Undo/redo functionality
