---

description: "Task list template for feature implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python project with requirements.txt
- [x] T003 [P] Create __init__.py files in all directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task model in src/todo_app/models/task.py
- [x] T005 Create in-memory task storage in src/todo_app/services/task_service.py
- [x] T006 Create console UI module in src/todo_app/ui/console.py
- [x] T007 Create main application entry point in src/todo_app/main.py
- [x] T008 Setup error handling infrastructure in src/todo_app/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with a required title and optional description

**Independent Test**: Can be fully tested by adding a task with a title and optional description, verifying it appears in the task list with a unique ID and incomplete status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Unit test for add_task functionality in tests/unit/test_task.py
- [x] T010 [P] [US1] Integration test for adding tasks in tests/integration/test_todo_app.py

### Implementation for User Story 1

- [x] T011 [US1] Implement add_task function in src/todo_app/services/task_service.py
- [x] T012 [US1] Add console input handling for adding tasks in src/todo_app/ui/console.py
- [x] T013 [US1] Connect add_task functionality to main loop in src/todo_app/main.py
- [x] T014 [US1] Add validation for required title in src/todo_app/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all their tasks with ID, title, description, and status

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list with all details displayed correctly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T015 [P] [US2] Unit test for view_tasks functionality in tests/unit/test_task.py
- [x] T016 [P] [US2] Integration test for viewing tasks in tests/integration/test_todo_app.py

### Implementation for User Story 2

- [x] T017 [US2] Implement view_tasks function in src/todo_app/services/task_service.py
- [x] T018 [US2] Add console display for viewing tasks in src/todo_app/ui/console.py
- [x] T019 [US2] Connect view_tasks functionality to main loop in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Allow users to mark tasks as complete or incomplete using the task ID

**Independent Test**: Can be fully tested by toggling a task's status and verifying the change is reflected when viewing tasks.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T020 [P] [US5] Unit test for toggle_task_status functionality in tests/unit/test_task.py
- [x] T021 [P] [US5] Integration test for toggling task status in tests/integration/test_todo_app.py

### Implementation for User Story 5

- [x] T022 [US5] Implement toggle_task_status function in src/todo_app/services/task_service.py
- [x] T023 [US5] Add console input handling for toggling task status in src/todo_app/ui/console.py
- [x] T024 [US5] Connect toggle_task_status functionality to main loop in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1, 2, and 5 should all work independently

---

## Phase 6: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Allow users to update task details (title and/or description) using the task ID

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected when viewing tasks.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T025 [P] [US3] Unit test for update_task functionality in tests/unit/test_task.py
- [x] T026 [P] [US3] Integration test for updating tasks in tests/integration/test_todo_app.py

### Implementation for User Story 3

- [x] T027 [US3] Implement update_task function in src/todo_app/services/task_service.py
- [x] T028 [US3] Add console input handling for updating tasks in src/todo_app/ui/console.py
- [x] T029 [US3] Connect update_task functionality to main loop in src/todo_app/main.py
- [x] T030 [US3] Add validation for required title in src/todo_app/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3, and 5 should all work independently

---

## Phase 7: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks by ID with confirmation

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T031 [P] [US4] Unit test for delete_task functionality in tests/unit/test_task.py
- [x] T032 [P] [US4] Integration test for deleting tasks in tests/integration/test_todo_app.py

### Implementation for User Story 4

- [x] T033 [US4] Implement delete_task function in src/todo_app/services/task_service.py
- [x] T034 [US4] Add console input handling for deleting tasks with confirmation in src/todo_app/ui/console.py
- [x] T035 [US4] Connect delete_task functionality to main loop in src/todo_app/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Documentation updates in docs/
- [x] T037 Error handling improvements across all functions
- [x] T038 [P] Additional unit tests in tests/unit/
- [x] T039 Input validation improvements
- [x] T040 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US5 but should be independently testable
- **User Story 4 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US5 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for add_task functionality in tests/unit/test_task.py"
Task: "Integration test for adding tasks in tests/integration/test_todo_app.py"

# Launch implementation tasks for User Story 1:
Task: "Implement add_task function in src/todo_app/services/task_service.py"
Task: "Add console input handling for adding tasks in src/todo_app/ui/console.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 5 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 4 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Story 3
   - Developer E: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence