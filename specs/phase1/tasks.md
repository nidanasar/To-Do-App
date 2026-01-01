# Tasks: Phase I In-Memory Python Console Todo

**Input**: Design documents from `specs/phase1/`
**Prerequisites**: plan.md (required), spec files (01-05), research.md, data-model.md

**Tests**: Included per plan.md test requirements and Constitution quality standards.

**Organization**: Tasks grouped by feature (Add, View, Update, Delete, Toggle) to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1=Add, US2=View, US3=Update, US4=Delete, US5=Toggle)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and configuration

- [ ] T001 Create project directory structure per plan.md: src/, src/models/, src/store/, src/services/, src/cli/, tests/, tests/unit/, tests/integration/
- [ ] T002 Create pyproject.toml with Python 3.13+ requirement and pytest dependency
- [ ] T003 [P] Create src/__init__.py with empty content
- [ ] T004 [P] Create src/models/__init__.py with empty content
- [ ] T005 [P] Create src/store/__init__.py with empty content
- [ ] T006 [P] Create src/services/__init__.py with empty content
- [ ] T007 [P] Create src/cli/__init__.py with empty content
- [ ] T008 [P] Create tests/__init__.py with empty content
- [ ] T009 [P] Create tests/unit/__init__.py with empty content
- [ ] T010 [P] Create tests/integration/__init__.py with empty content

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Core Components)

**Purpose**: Core infrastructure that MUST be complete before ANY feature can be implemented

**⚠️ CRITICAL**: No feature work can begin until this phase is complete

- [ ] T011 Create Task dataclass in src/models/task.py with fields: id (int), title (str), description (str=""), completed (bool=False)
- [ ] T012 Create ServiceResult dataclass in src/services/task_service.py with fields: success (bool), message (str), data (Task | list[Task] | None = None)
- [ ] T013 Create TaskStore class in src/store/task_store.py with __init__ (initializes _tasks dict and _next_id=1)
- [ ] T014 Implement TaskStore.create() in src/store/task_store.py: assign sequential ID, store task, return Task
- [ ] T015 Implement TaskStore.get() in src/store/task_store.py: return Task or None if not found
- [ ] T016 Implement TaskStore.get_all() in src/store/task_store.py: return list[Task] ordered by ID ascending
- [ ] T017 Implement TaskStore.update() in src/store/task_store.py: update title/description if provided, return Task or None
- [ ] T018 Implement TaskStore.delete() in src/store/task_store.py: remove task, return bool (True if deleted)
- [ ] T019 Implement TaskStore.toggle_complete() in src/store/task_store.py: flip completed status, return Task or None
- [ ] T020 Create TaskService class in src/services/task_service.py with __init__(store: TaskStore)
- [ ] T021 [P] Write unit test test_task_creation_defaults in tests/unit/test_task.py: verify completed=False by default
- [ ] T022 [P] Write unit test test_task_fields in tests/unit/test_task.py: verify all fields accessible
- [ ] T023 [P] Write unit test test_create_assigns_sequential_ids in tests/unit/test_task_store.py
- [ ] T024 [P] Write unit test test_create_never_reuses_deleted_ids in tests/unit/test_task_store.py
- [ ] T025 [P] Write unit test test_get_returns_task in tests/unit/test_task_store.py
- [ ] T026 [P] Write unit test test_get_returns_none_for_missing in tests/unit/test_task_store.py
- [ ] T027 [P] Write unit test test_get_all_returns_empty_list in tests/unit/test_task_store.py
- [ ] T028 [P] Write unit test test_get_all_returns_ordered_by_id in tests/unit/test_task_store.py
- [ ] T029 [P] Write unit test test_update_modifies_fields in tests/unit/test_task_store.py
- [ ] T030 [P] Write unit test test_update_returns_none_for_missing in tests/unit/test_task_store.py
- [ ] T031 [P] Write unit test test_delete_removes_task in tests/unit/test_task_store.py
- [ ] T032 [P] Write unit test test_delete_returns_false_for_missing in tests/unit/test_task_store.py
- [ ] T033 [P] Write unit test test_toggle_flips_completed in tests/unit/test_task_store.py
- [ ] T034 Run pytest tests/unit/test_task.py tests/unit/test_task_store.py and verify all tests pass

**Checkpoint**: Foundation ready - feature implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with title and optional description

**Independent Test**: Run app, select option 1, enter title, verify "Success: Task N created" message

### Tests for User Story 1

- [ ] T035 [P] [US1] Write unit test test_add_validates_empty_title in tests/unit/test_task_service.py
- [ ] T036 [P] [US1] Write unit test test_add_validates_whitespace_title in tests/unit/test_task_service.py
- [ ] T037 [P] [US1] Write unit test test_add_validates_title_length in tests/unit/test_task_service.py (>100 chars)
- [ ] T038 [P] [US1] Write unit test test_add_validates_description_length in tests/unit/test_task_service.py (>500 chars)
- [ ] T039 [P] [US1] Write unit test test_add_success_message in tests/unit/test_task_service.py: verify "Success: Task N created"

### Implementation for User Story 1

- [ ] T040 [US1] Implement TaskService.add_task() in src/services/task_service.py: validate title (non-empty, ≤100 chars), validate description (≤500 chars), call store.create(), return ServiceResult
- [ ] T041 [US1] Create handle_add() function in src/cli/handlers.py: prompt "Enter task title:", prompt "Enter description (optional):", call service.add_task(), print result message
- [ ] T042 [US1] Run pytest tests/unit/test_task_service.py -k "add" and verify all add tests pass

**Checkpoint**: Add Task feature complete and independently testable

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Users can view all tasks with status indicators and descriptions

**Independent Test**: Add 2-3 tasks, select option 2, verify all tasks displayed with [ ]/[x] and descriptions

### Tests for User Story 2

- [ ] T043 [P] [US2] Write unit test test_list_returns_all_tasks in tests/unit/test_task_service.py
- [ ] T044 [P] [US2] Write unit test test_list_returns_empty_result in tests/unit/test_task_service.py

### Implementation for User Story 2

- [ ] T045 [US2] Implement TaskService.list_tasks() in src/services/task_service.py: call store.get_all(), return ServiceResult with task list
- [ ] T046 [US2] Create handle_view() function in src/cli/handlers.py: call service.list_tasks(), if empty print "No tasks found. Add a task to get started!", else print "=== Your Tasks ===" and format each task as "[ ] N. Title" or "[x] N. Title" with description indented on next line if present
- [ ] T047 [US2] Run pytest tests/unit/test_task_service.py -k "list" and verify all list tests pass

**Checkpoint**: View Task List feature complete and independently testable

---

## Phase 5: User Story 3 - Update Task (Priority: P1)

**Goal**: Users can update task title and/or description, pressing Enter to keep existing values

**Independent Test**: Add task, select option 3, enter ID, modify title, verify changes in view

### Tests for User Story 3

- [ ] T048 [P] [US3] Write unit test test_update_validates_task_exists in tests/unit/test_task_service.py
- [ ] T049 [P] [US3] Write unit test test_update_validates_title_if_provided in tests/unit/test_task_service.py
- [ ] T050 [P] [US3] Write unit test test_update_keeps_existing_on_none in tests/unit/test_task_service.py
- [ ] T051 [P] [US3] Write unit test test_update_success_message in tests/unit/test_task_service.py

### Implementation for User Story 3

- [ ] T052 [US3] Implement TaskService.update_task() in src/services/task_service.py: validate ID exists, validate title if provided (non-empty, ≤100 chars), validate description if provided (≤500 chars), call store.update(), return ServiceResult
- [ ] T053 [US3] Create handle_update() function in src/cli/handlers.py: prompt "Enter task ID to update:", validate ID is integer, prompt "Enter new title (press Enter to keep \"[current]\"):", prompt "Enter new description (press Enter to keep current):", call service.update_task(), print result message
- [ ] T054 [US3] Run pytest tests/unit/test_task_service.py -k "update" and verify all update tests pass

**Checkpoint**: Update Task feature complete and independently testable

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: Users can permanently delete tasks by ID

**Independent Test**: Add task, select option 4, enter ID, verify "Success: Task N deleted" and task removed from list

### Tests for User Story 4

- [ ] T055 [P] [US4] Write unit test test_delete_validates_task_exists in tests/unit/test_task_service.py
- [ ] T056 [P] [US4] Write unit test test_delete_success_message in tests/unit/test_task_service.py

### Implementation for User Story 4

- [ ] T057 [US4] Implement TaskService.delete_task() in src/services/task_service.py: call store.delete(), return ServiceResult with success/error message
- [ ] T058 [US4] Create handle_delete() function in src/cli/handlers.py: prompt "Enter task ID to delete:", validate ID is integer, call service.delete_task(), print result message
- [ ] T059 [US4] Run pytest tests/unit/test_task_service.py -k "delete" and verify all delete tests pass

**Checkpoint**: Delete Task feature complete and independently testable

---

## Phase 7: User Story 5 - Toggle Complete (Priority: P1)

**Goal**: Users can toggle task completion status between complete and incomplete

**Independent Test**: Add task, select option 5, enter ID, verify status toggles in view

### Tests for User Story 5

- [ ] T060 [P] [US5] Write unit test test_toggle_validates_task_exists in tests/unit/test_task_service.py
- [ ] T061 [P] [US5] Write unit test test_toggle_message_complete in tests/unit/test_task_service.py: "Success: Task N marked as complete"
- [ ] T062 [P] [US5] Write unit test test_toggle_message_incomplete in tests/unit/test_task_service.py: "Success: Task N marked as incomplete"

### Implementation for User Story 5

- [ ] T063 [US5] Implement TaskService.toggle_task() in src/services/task_service.py: call store.toggle_complete(), return ServiceResult with appropriate message based on new status
- [ ] T064 [US5] Create handle_toggle() function in src/cli/handlers.py: prompt "Enter task ID to toggle:", validate ID is integer, call service.toggle_task(), print result message
- [ ] T065 [US5] Run pytest tests/unit/test_task_service.py -k "toggle" and verify all toggle tests pass

**Checkpoint**: Toggle Complete feature complete and independently testable

---

## Phase 8: CLI Integration (Menu and Main Loop)

**Goal**: Wire all handlers into menu-driven interface

- [ ] T066 Create display_menu() function in src/cli/menu.py: print "=== Todo App ===" header and options 1-6
- [ ] T067 Create get_user_choice() function in src/cli/menu.py: read input, validate 1-6, return int or print "Error: Invalid option. Please enter a number 1-6"
- [ ] T068 Create main_loop() function in src/cli/menu.py: instantiate TaskStore and TaskService, loop displaying menu, get choice, dispatch to handlers (1=add, 2=view, 3=update, 4=delete, 5=toggle, 6=exit with "Goodbye!")
- [ ] T069 Create src/__main__.py: import and call main_loop() from src.cli.menu
- [ ] T070 [P] Write integration test test_add_and_view_task in tests/integration/test_cli.py
- [ ] T071 [P] Write integration test test_update_task in tests/integration/test_cli.py
- [ ] T072 [P] Write integration test test_delete_task in tests/integration/test_cli.py
- [ ] T073 [P] Write integration test test_toggle_task in tests/integration/test_cli.py
- [ ] T074 [P] Write integration test test_invalid_menu_option in tests/integration/test_cli.py
- [ ] T075 [P] Write integration test test_exit_option in tests/integration/test_cli.py
- [ ] T076 Run pytest tests/integration/test_cli.py and verify all integration tests pass

**Checkpoint**: Full CLI integration complete

---

## Phase 9: Polish & Verification

**Purpose**: Final validation and documentation

- [ ] T077 Run full test suite: pytest tests/ -v and verify all tests pass
- [ ] T078 Manually test app end-to-end: python -m src, exercise all 5 features, verify exit
- [ ] T079 Create README.md with: project description, setup instructions (uv sync), run instructions (python -m src), usage examples
- [ ] T080 Verify all acceptance criteria from specs are met

**Checkpoint**: Phase I complete and ready for demo

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all features
- **Features (Phases 3-7)**: All depend on Foundational phase completion
  - Features can proceed sequentially (recommended) or in parallel
- **CLI Integration (Phase 8)**: Depends on all feature implementations (T040-T064)
- **Polish (Phase 9)**: Depends on CLI Integration completion

### Feature Dependencies

- **US1 Add Task**: Requires Foundational only - no dependencies on other features
- **US2 View List**: Requires Foundational only - can proceed in parallel with US1
- **US3 Update Task**: Requires Foundational only - can proceed in parallel
- **US4 Delete Task**: Requires Foundational only - can proceed in parallel
- **US5 Toggle Complete**: Requires Foundational only - can proceed in parallel

### Within Each Feature

- Tests SHOULD be written first (TDD approach from constitution)
- Service implementation before CLI handler
- Run feature-specific tests before proceeding

### Parallel Opportunities

- All Setup T003-T010 can run in parallel
- All Foundational tests T021-T033 can run in parallel
- All feature test tasks marked [P] can run in parallel within their phase
- Different features can be worked on in parallel after Foundational completes

---

## Parallel Example: Setup Phase

```bash
# Launch all __init__.py creations together:
T003: Create src/__init__.py
T004: Create src/models/__init__.py
T005: Create src/store/__init__.py
T006: Create src/services/__init__.py
T007: Create src/cli/__init__.py
T008: Create tests/__init__.py
T009: Create tests/unit/__init__.py
T010: Create tests/integration/__init__.py
```

---

## Implementation Strategy

### MVP First (Add + View Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: Add Task (US1)
4. Complete Phase 4: View List (US2)
5. **STOP and VALIDATE**: Can add and view tasks
6. Continue with Update, Delete, Toggle

### Full Phase I Delivery

1. Setup → Foundational → All 5 Features → CLI Integration → Polish
2. Each feature tested independently
3. Full integration test at end
4. Demo-ready console app

---

## Summary

| Phase | Tasks | Parallel | Description |
|-------|-------|----------|-------------|
| 1. Setup | T001-T010 | 8 | Project structure |
| 2. Foundational | T011-T034 | 13 | Core components + store tests |
| 3. US1 Add | T035-T042 | 5 | Add task feature |
| 4. US2 View | T043-T047 | 2 | View list feature |
| 5. US3 Update | T048-T054 | 4 | Update task feature |
| 6. US4 Delete | T055-T059 | 2 | Delete task feature |
| 7. US5 Toggle | T060-T065 | 3 | Toggle complete feature |
| 8. CLI | T066-T076 | 6 | Menu integration |
| 9. Polish | T077-T080 | 0 | Final validation |

**Total**: 80 tasks, 43 parallelizable
