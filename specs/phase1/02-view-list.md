# Feature Specification: View Task List

**Feature**: View Task List
**Created**: 2026-01-01
**Status**: Draft
**Phase**: I (In-Memory Console Todo)
**Global Decisions**: See [00-global-decisions.md](./00-global-decisions.md)

## Overview

Allow users to view all tasks in the todo list, displaying their ID, title, description (if any), and completion status.

## User Scenarios & Testing

### User Story 1 - View All Tasks (Priority: P1)

As a user, I want to see all my tasks at a glance so I can understand what I need to do.

**Why this priority**: Core functionality - users must see their tasks to manage them.

**Independent Test**: Can be tested by adding 2-3 tasks and selecting "View Tasks" to verify all are displayed correctly.

**Acceptance Scenarios**:

1. **Given** the task list contains tasks with IDs 1, 2, and 3, **When** I select "View Tasks", **Then** I see all three tasks listed with their ID, title, description, and completion status.

2. **Given** task 1 has title "Buy groceries" and is incomplete, **When** I view the list, **Then** task 1 shows `[ ] 1. Buy groceries`.

3. **Given** task 2 has title "Call mom" and is complete, **When** I view the list, **Then** task 2 shows `[x] 2. Call mom`.

---

### User Story 2 - View Empty List (Priority: P1)

As a user, I want to see a clear message when I have no tasks so I know the list is empty, not broken.

**Why this priority**: Essential for user confidence - empty state must be clearly communicated.

**Independent Test**: Can be tested by launching the app fresh and selecting "View Tasks" without adding any tasks.

**Acceptance Scenarios**:

1. **Given** the task list is empty, **When** I select "View Tasks", **Then** I see "No tasks found. Add a task to get started!"

---

### User Story 3 - View Task with Description (Priority: P2)

As a user, I want to see task descriptions when viewing the list so I have full context.

**Why this priority**: Important for usability but not blocking core functionality.

**Independent Test**: Can be tested by adding a task with a description and verifying it displays on the second line.

**Acceptance Scenarios**:

1. **Given** a task exists with title "Finish report" and description "Q4 financial summary", **When** I view the list, **Then** I see the description indented below the title.

---

### Edge Cases

- What happens when a task has no description? → Only title line is shown (no empty description line)
- What happens when description is very long (500 chars)? → Display full description, wrapped if terminal supports it
- What happens when there are many tasks (e.g., 50)? → All tasks are displayed (no pagination in Phase I)

## Requirements

### Functional Requirements

- **FR-001**: System MUST display all tasks when "View Tasks" is selected
- **FR-002**: System MUST show task ID, completion status indicator, and title on the main line
- **FR-003**: System MUST use `[ ]` for incomplete tasks and `[x]` for complete tasks
- **FR-004**: System MUST display description on a separate indented line if present
- **FR-005**: System MUST NOT display an empty description line for tasks without descriptions
- **FR-006**: System MUST display "No tasks found. Add a task to get started!" for empty lists
- **FR-007**: System MUST display tasks in ID order (ascending)
- **FR-008**: System MUST return to main menu after displaying the list

### Key Entities

- **Task**: The entity being displayed. See data model in [00-global-decisions.md](./00-global-decisions.md).

## Inputs

None required. User selects option 2 from the menu.

## Outputs

### List Format (Tasks Exist)
```
=== Your Tasks ===
[ ] 1. Buy groceries
    Milk, eggs, bread
[x] 2. Call mom
[ ] 3. Finish report
    Q4 financial summary due Friday
```

### Empty List Format
```
No tasks found. Add a task to get started!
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

Select option: 2

=== Your Tasks ===
[ ] 1. Buy groceries
    Milk, eggs, bread
[x] 2. Call mom

=== Todo App ===
...
```

## Success Criteria

### Measurable Outcomes

- **SC-001**: Task list displays within 1 second regardless of task count
- **SC-002**: 100% of tasks are displayed accurately (no missing or duplicated tasks)
- **SC-003**: Completion status is visually distinguishable at a glance
- **SC-004**: Users can identify task status in under 2 seconds per task

## Non-Goals

The following are explicitly excluded from Phase I:

- Filtering by completion status
- Sorting options (always ID order)
- Pagination for long lists
- Search functionality
- Color coding or formatting
- Due date display
- Priority indicators
