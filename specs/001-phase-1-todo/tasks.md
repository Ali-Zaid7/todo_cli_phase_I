# Implementation Tasks: Phase I In-Memory Todo Application

**Feature**: Phase I In-Memory Todo Application
**Branch**: `001-phase-1-todo`
**Spec**: `specs/001-phase-1-todo/spec.md`
**Plan**: `specs/001-phase-1-todo/plan.md`

## Overview

This document outlines the implementation tasks for the Phase I Todo Console Application. The implementation follows clean architecture principles with distinct Domain, Application, Infrastructure, and Presentation layers. Each task is designed to build upon the previous ones while maintaining loose coupling between components.

## Phase 1: Project Foundation Setup

**Goal**: Initialize Python project structure and configure development environment

- [X] T001 Create project root directory structure
- [X] T002 Initialize Python project with uv: `uv init`
- [X] T003 Create pyproject.toml with Python 3.13+ requirement
- [X] T004 Add project dependencies to pyproject.toml (pytest for testing)
- [X] T005 Create src/ directory structure per implementation plan
- [X] T006 Create tests/ directory structure per implementation plan
- [X] T007 Create specs/001-phase-1-todo/ directory for documentation
- [X] T008 Set up basic configuration files (.gitignore, .python-version)

## Phase 2: Foundational Components

**Goal**: Implement foundational components that all user stories depend on

- [X] T009 [P] Create domain layer package structure: src/domain/__init__.py
- [X] T010 [P] Create application layer package structure: src/application/__init__.py
- [X] T011 [P] Create infrastructure layer package structure: src/infrastructure/__init__.py
- [X] T012 [P] Create presentation layer package structure: src/presentation/__init__.py
- [X] T013 [P] Create domain/entities package: src/domain/entities/__init__.py
- [X] T014 [P] Create domain/exceptions package: src/domain/exceptions/__init__.py
- [X] T015 [P] Create application/services package: src/application/services/__init__.py
- [X] T016 [P] Create application/dtos package: src/application/dtos/__init__.py
- [X] T017 [P] Create application/protocols package: src/application/protocols/__init__.py
- [X] T018 [P] Create infrastructure/repositories package: src/infrastructure/repositories/__init__.py
- [X] T019 [P] Create infrastructure/adapters package: src/infrastructure/adapters/__init__.py
- [X] T020 [P] Create presentation/cli package: src/presentation/cli/__init__.py
- [X] T021 [P] Create presentation/console package: src/presentation/console/__init__.py

## Phase 3: Domain Layer Implementation [US1]

**Goal**: Implement core domain entity and validation rules for task creation and viewing (P1 priority)

**Independent Test**: Domain entity properly validates task creation rules and can represent task state correctly

- [X] T022 [P] [US1] Create TaskId value object in src/domain/entities/task_id.py with validation rules
- [X] T023 [P] [US1] Create Task domain entity in src/domain/entities/task.py with business rules
- [X] T024 [US1] Implement Task entity validation for title (non-empty after trim)
- [X] T025 [US1] Implement Task entity immutability (frozen dataclass)
- [X] T026 [US1] Implement Task completion state methods (complete(), incomplete())
- [X] T027 [US1] Implement Task update method for title/description changes
- [X] T028 [P] [US1] Create domain exceptions in src/domain/exceptions/todo_exceptions.py
- [X] T029 [P] [US1] Create InvalidTaskTitleError exception
- [X] T030 [P] [US1] Create TaskNotFoundError exception
- [X] T031 [US1] Write unit tests for Task entity in tests/unit/domain/test_task.py
- [X] T032 [US1] Write unit tests for TaskId value object in tests/unit/domain/test_task_id.py

## Phase 4: Application Layer - Repository Protocol [US1]

**Goal**: Implement repository abstraction for task persistence operations

**Independent Test**: Repository protocol correctly defines required operations for task management

- [X] T033 [P] [US1] Create repository protocol in src/application/protocols/repository_protocol.py
- [X] T034 [P] [US1] Define save() method signature in TaskRepository protocol
- [X] T035 [P] [US1] Define find_by_id() method signature in TaskRepository protocol
- [X] T036 [P] [US1] Define find_all() method signature in TaskRepository protocol
- [X] T037 [P] [US1] Define delete() method signature in TaskRepository protocol
- [X] T038 [P] [US1] Define next_id() method signature in TaskRepository protocol
- [X] T039 [US1] Write contract tests for repository protocol in tests/contract/test_repository_protocol.py

## Phase 5: Infrastructure Layer - In-Memory Repository [US1]

**Goal**: Implement concrete in-memory repository for task storage

**Independent Test**: In-memory repository correctly implements all required operations

- [X] T040 [P] [US1] Create in-memory repository in src/infrastructure/repositories/in_memory_task_repository.py
- [X] T041 [US1] Implement _tasks dictionary for storage in InMemoryTaskRepository
- [X] T042 [US1] Implement _next_id counter for unique ID generation
- [X] T043 [US1] Implement save() method to store tasks
- [X] T044 [US1] Implement find_by_id() method to retrieve tasks by ID
- [X] T045 [US1] Implement find_all() method to retrieve all tasks
- [X] T046 [US1] Implement delete() method to remove tasks by ID
- [X] T047 [US1] Implement next_id() method to generate unique IDs
- [X] T048 [US1] Write unit tests for in-memory repository in tests/unit/infrastructure/test_in_memory_repository.py

## Phase 6: Application Layer - DTOs [US1]

**Goal**: Implement data transfer objects for application layer operations

**Independent Test**: DTOs correctly transfer data between presentation and application layers

- [X] T049 [P] [US1] Create DTO module in src/application/dtos/task_dtos.py
- [X] T050 [P] [US1] Create CreateTaskRequest DTO with title and description fields
- [X] T051 [P] [US1] Create UpdateTaskRequest DTO with optional title and description fields
- [X] T052 [P] [US1] Create DeleteTaskRequest DTO with task ID field
- [X] T053 [P] [US1] Create ToggleCompleteRequest DTO with task ID and completion status
- [X] T054 [P] [US1] Create TaskResponse DTO with all task fields
- [X] T055 [P] [US1] Create TaskListResponse DTO with list of TaskResponse objects
- [X] T056 [P] [US1] Add from_entity() method to TaskResponse for conversion from domain entity
- [X] T057 [US1] Write unit tests for DTOs in tests/unit/application/test_task_dtos.py

## Phase 7: Application Layer - Todo Service [US1]

**Goal**: Implement main service for task operations (create and list tasks)

**Independent Test**: Todo service can create and list tasks following business rules

- [X] T058 [P] [US1] Create TodoService in src/application/services/todo_service.py
- [X] T059 [US1] Implement __init__ method with repository dependency injection
- [X] T060 [US1] Implement create_task() method with validation and creation logic
- [X] T061 [US1] Implement get_all_tasks() method to retrieve all tasks
- [X] T062 [US1] Implement get_task_by_id() method to retrieve specific task
- [X] T063 [US1] Add proper error handling for missing tasks
- [X] T064 [US1] Write unit tests for TodoService create/list operations in tests/unit/application/test_todo_service.py
- [X] T065 [US1] Test validation of empty titles in create_task()

## Phase 8: Presentation Layer - Console I/O [US1]

**Goal**: Implement console input/output abstraction for CLI interface

**Independent Test**: Console I/O can properly handle user input and output formatting

- [X] T066 [P] [US1] Create console I/O module in src/presentation/console/console_io.py
- [X] T067 [US1] Implement get_input() method for reading user input
- [X] T068 [US1] Implement display_output() method for showing formatted output
- [X] T069 [US1] Implement display_error() method for showing error messages
- [X] T070 [US1] Implement display_menu() method for showing command menu
- [X] T071 [US1] Write unit tests for console I/O in tests/unit/presentation/test_console_io.py

## Phase 9: Presentation Layer - CLI Commands [US1]

**Goal**: Implement CLI command handlers for task creation and viewing

**Independent Test**: CLI can accept user input to create and view tasks

- [X] T072 [P] [US1] Create commands package: src/presentation/cli/commands/__init__.py
- [X] T073 [P] [US1] Create add command module in src/presentation/cli/commands/add_command.py
- [X] T074 [US1] Implement AddCommand class that handles task creation
- [X] T075 [US1] Connect AddCommand to TodoService create_task() method
- [X] T076 [P] [US1] Create list command module in src/presentation/cli/commands/list_command.py
- [X] T077 [US1] Implement ListCommand class that handles task listing
- [X] T078 [US1] Connect ListCommand to TodoService get_all_tasks() method
- [X] T079 [US1] Write unit tests for add command in tests/unit/presentation/test_add_command.py
- [X] T080 [US1] Write unit tests for list command in tests/unit/presentation/test_list_command.py

## Phase 10: Presentation Layer - CLI Application [US1]

**Goal**: Implement main CLI application controller with menu system

**Independent Test**: CLI application can start and allow user to create/view tasks

- [X] T081 [US1] Create main CLI controller in src/presentation/cli/cli_app.py
- [X] T082 [US1] Implement __init__ with service and console I/O dependencies
- [X] T083 [US1] Implement main loop with menu display and command routing
- [X] T084 [US1] Implement command parsing and validation
- [X] T085 [US1] Implement graceful exit functionality
- [X] T086 [US1] Connect CLI app to AddCommand and ListCommand
- [X] T087 [US1] Write integration test for CLI flow in tests/integration/test_cli_to_application_flow.py
- [X] T088 [US1] Create main entry point in src/presentation/cli/main.py

## Phase 11: Application Layer - Update Operations [US2]

**Goal**: Extend Todo service to support task updates (P2 priority)

**Independent Test**: Todo service can update task title and description with proper validation

- [X] T089 [US2] Enhance TodoService with update_task() method
- [X] T090 [US2] Implement validation to ensure at least one field is provided for update
- [X] T091 [US2] Implement validation to ensure title is not empty when provided
- [X] T092 [US2] Implement proper error handling for non-existent tasks
- [X] T093 [US2] Write unit tests for update operations in tests/unit/application/test_todo_service.py
- [X] T094 [US2] Test validation of empty titles in update operations

## Phase 12: Presentation Layer - Update Command [US2]

**Goal**: Implement CLI command for task updates

**Independent Test**: CLI can accept user input to update task details

- [X] T095 [P] [US2] Create update command module in src/presentation/cli/commands/update_command.py
- [X] T096 [US2] Implement UpdateCommand class that handles task updates
- [X] T097 [US2] Connect UpdateCommand to TodoService update_task() method
- [X] T098 [US2] Handle user input for task ID, new title, and new description
- [X] T099 [US2] Write unit tests for update command in tests/unit/presentation/test_update_command.py
- [X] T100 [US2] Update CLI controller to include update command in command routing

## Phase 13: Application Layer - Completion Operations [US3]

**Goal**: Extend Todo service to support task completion toggling (P2 priority)

**Independent Test**: Todo service can toggle task completion status correctly

- [X] T101 [US3] Enhance TodoService with toggle_task_completion() method
- [X] T102 [US3] Implement proper error handling for non-existent tasks
- [X] T103 [US3] Return updated task with new completion status
- [X] T104 [US3] Write unit tests for completion operations in tests/unit/application/test_todo_service.py

## Phase 14: Presentation Layer - Completion Command [US3]

**Goal**: Implement CLI command for task completion

**Independent Test**: CLI can accept user input to toggle task completion status

- [X] T105 [P] [US3] Create complete command module in src/presentation/cli/commands/complete_command.py
- [X] T106 [US3] Implement CompleteCommand class that handles completion toggling
- [X] T107 [US3] Connect CompleteCommand to TodoService toggle_task_completion() method
- [X] T108 [US3] Handle user input for task ID and completion status
- [X] T109 [US3] Write unit tests for complete command in tests/unit/presentation/test_complete_command.py
- [X] T110 [US3] Update CLI controller to include complete command in command routing

## Phase 15: Application Layer - Deletion Operations [US4]

**Goal**: Extend Todo service to support task deletion (P3 priority)

**Independent Test**: Todo service can delete tasks by ID with proper validation

- [X] T111 [US4] Enhance TodoService with delete_task() method
- [X] T112 [US4] Implement proper error handling for non-existent tasks
- [X] T113 [US4] Write unit tests for deletion operations in tests/unit/application/test_todo_service.py

## Phase 16: Presentation Layer - Deletion Command [US4]

**Goal**: Implement CLI command for task deletion

**Independent Test**: CLI can accept user input to delete tasks

- [X] T114 [P] [US4] Create delete command module in src/presentation/cli/commands/delete_command.py
- [X] T115 [US4] Implement DeleteCommand class that handles task deletion
- [X] T116 [US4] Connect DeleteCommand to TodoService delete_task() method
- [X] T117 [US4] Handle user input for task ID
- [X] T118 [US4] Write unit tests for delete command in tests/unit/presentation/test_delete_command.py
- [X] T119 [US4] Update CLI controller to include delete command in command routing

## Phase 17: Integration and End-to-End Testing

**Goal**: Validate complete user workflows across all layers

- [X] T120 Write comprehensive integration tests for all user stories in tests/integration/test_user_workflows.py
- [X] T121 Test complete user scenario: add → list → update → complete → delete
- [X] T122 Test error scenarios: invalid IDs, empty titles, non-existent tasks
- [X] T123 Write contract tests to validate application layer interfaces in tests/contract/test_application_contract.py

## Phase 18: Polish & Cross-Cutting Concerns

**Goal**: Complete the application with proper documentation and quality measures

- [X] T124 Update README.md with Phase I scope and architecture
- [X] T125 Add usage examples to documentation
- [X] T126 Create proper error handling and user-friendly messages
- [X] T127 Implement input validation for all CLI commands
- [X] T128 Add type hints throughout the codebase where missing
- [X] T129 Run full test suite and ensure all tests pass
- [X] T130 Perform manual testing of all CLI functionality
- [X] T131 Document how Phase I maps forward to Phase II and Phase III in README.md

## Dependencies Between User Stories

1. **US1 (Create/View Tasks)** - Foundation for all other stories
2. **US2 (Update Tasks)** - Depends on US1 (needs existing tasks to update)
3. **US3 (Complete Tasks)** - Depends on US1 (needs existing tasks to complete)
4. **US4 (Delete Tasks)** - Depends on US1 (needs existing tasks to delete)

## Parallel Execution Opportunities

- Tasks T009-T021 can be executed in parallel to set up package structures
- Domain entity and exception tasks (T022-T030) can be developed in parallel
- DTO tasks (T049-T057) can be developed in parallel
- All command modules (T072-T076, T095, T105, T114) can be developed in parallel
- Unit tests for different components can be written in parallel

## Implementation Strategy

**MVP Scope**: Complete Phase 1 (Foundation), Phase 2 (Foundational), Phase 3 (Domain), Phase 4 (Repository Protocol), Phase 5 (In-Memory Repository), Phase 6 (DTOs), Phase 7 (Todo Service - create/list), Phase 8 (Console I/O), Phase 9 (Commands and CLI App) to achieve US1 functionality.

**Incremental Delivery**: Each phase builds upon the previous one, delivering a working subset of functionality that can be tested independently. After US1 is complete, we can move to US2 (update functionality), then US3 (completion), then US4 (deletion).

**Quality Assurance**: Each user story includes its own unit tests, and integration tests validate cross-layer functionality. Contract tests ensure interface stability for future phases.