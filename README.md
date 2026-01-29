# Phase I In-Memory Todo Application

This is Phase I of a multi-phase Todo system that will evolve into a REST-based web app (Phase II), an AI chatbot using MCP tools (Phase III), and a cloud-native Kubernetes deployment (Phases IV–V).

## Table of Contents
1. [Architecture](#architecture)
2. [Features](#features)
3. [Running the Application](#running-the-application)
4. [Clean Architecture Benefits](#clean-architecture-benefits)
5. [Project Structure](#project-structure)
6. [How This Phase Maps to Future Phases](#how-this-phase-maps-to-future-phases)
7. [Testing](#testing)
8. [Detailed Working Guide](#detailed-working-guide)
9. [Code Structure Documentation](#code-structure-documentation)

## Architecture

The application follows clean architecture principles with distinct layers:

- **Domain Layer**: Contains the Task entity with business rules and validation
- **Application Layer**: Contains the TodoService with reusable operations
- **Infrastructure Layer**: Contains the in-memory repository implementation
- **Presentation Layer**: Contains the CLI interface

## Features

- Add tasks with title and optional description
- List all tasks with their status
- Update task title and description
- Mark tasks as complete/incomplete
- Delete tasks
- All data stored in memory only (lost on exit)

## Running the Application

```bash
# Install dependencies
uv sync

# Run the application
uv run python -m src.presentation.cli.main

# Or if installed as a package
todo-app
```

## Clean Architecture Benefits

This implementation separates business logic from the CLI interface, allowing the same core logic to be reused by:

- REST APIs in Phase II
- MCP tools in Phase III
- Event-driven services in Phase V

## Project Structure

```
src/
├── domain/                 # Domain layer: Task entity, business rules
│   ├── entities/
│   │   ├── task.py         # Task entity with validation rules
│   │   └── task_id.py      # TaskId value object
│   └── exceptions/
│       └── todo_exceptions.py  # Custom domain exceptions
├── application/            # Application layer: Use cases/services
│   ├── services/
│   │   └── todo_service.py # Main Todo service orchestrating operations
│   ├── dtos/
│   │   └── task_dtos.py    # Data transfer objects
│   └── protocols/
│       └── repository_protocol.py  # Abstract repository protocol
├── infrastructure/         # Infrastructure: In-memory storage
│   └── repositories/
│       └── in_memory_task_repository.py  # Concrete in-memory implementation
└── presentation/           # Presentation layer: CLI interface
    ├── cli/
    │   ├── main.py         # Main CLI entry point
    │   ├── cli_app.py      # CLI application controller
    │   └── commands/       # CLI command handlers
    └── console/
        └── console_io.py   # Console input/output abstraction
```

## How This Phase Maps to Future Phases

- **Phase II**: The application layer services can be directly mapped to REST endpoints
- **Phase III**: The same services can be exposed as MCP tools for AI agents
- **Phase V**: The repository abstraction allows easy transition to distributed storage

## Testing

Run all tests:
```bash
uv run pytest
```

All 86 tests (unit, integration, and contract) pass successfully.

## Detailed Working Guide

### Step 1: Setup the Environment
E:\humanoid-book\phase-1-edited\
Run the command: `uv sync`
#Result:
E:\humanoid-book\phase-1-edited\> Installing dependencies for default features...

### Step 2: Run the Application
E:\humanoid-book\phase-1-edited\
Run the command: `uv run python src/presentation/cli/main.py`
#Result:
E:\humanoid-book\phase-1-edited\> Welcome to the Todo Application!

Todo Application
================
1. Add Task
2. List Tasks
3. Update Task
4. Complete Task
5. Delete Task
6. Exit

Enter your choice (1-6):

### Step 3: Add a Task
When prompted: `Enter your choice (1-6): 1`
#Result:
Title: Buy groceries
Description (optional): Milk, eggs, bread

Task 1 created successfully: Buy groceries

Press Enter to continue...

### Step 4: List Tasks
When prompted: `Enter your choice (1-6): 2`
#Result:
Tasks (1 total, 0 completed, 1 pending):
--------------------------------------------------
[1] Buy groceries
    Milk, eggs, bread
    Status: Incomplete

Press Enter to continue...

### Step 5: Update a Task
When prompted: `Enter your choice (1-6): 3`
#Result:
Task ID: 1
New title (press Enter to skip): Updated groceries
New description (press Enter to skip): Fruits and vegetables

Task 1 updated successfully: Updated groceries

Press Enter to continue...

### Step 6: Complete a Task
When prompted: `Enter your choice (1-6): 4`
#Result:
Task ID: 1
Mark as complete (c) or incomplete (i)? [c/i]: c

Task 1 marked as Complete

Press Enter to continue...

### Step 7: Delete a Task
When prompted: `Enter your choice (1-6): 5`
#Result:
Task ID: 1
Are you sure you want to delete task 1? (y/N): y

Task 1 deleted successfully

Press Enter to continue...

### Step 8: Exit the Application
When prompted: `Enter your choice (1-6): 6`
#Result:
Thank you for using the Todo Application!

## Code Structure Documentation

### Domain Layer

#### src/domain/entities/task_id.py
This file contains the `TaskId` value object that represents a unique identifier for tasks. It enforces the business rule that the value must be positive (> 0) and is immutable after creation. The class includes validation in `__post_init__` to ensure the value is positive, and provides methods for equality comparison and conversion to integer.

#### src/domain/entities/task.py
This file contains the `Task` domain entity representing a todo item with core business attributes and validation rules. The entity includes:
- Properties: id (TaskId), title (str), description (Optional[str]), completed (bool), created_at (datetime)
- Business rules: ID must be unique within session, title cannot be empty or whitespace-only, created timestamp is immutable, status can be toggled between complete/incomplete
- Methods: `complete()` returns a new Task instance with completed status set to True, `incomplete()` returns a new Task instance with completed status set to False, `update()` returns a new Task instance with updated attributes
- Validation: The `__post_init__` method validates that the title is not empty or whitespace-only

#### src/domain/exceptions/todo_exceptions.py
This file defines custom domain exceptions for the Todo application:
- `TodoDomainError`: Base exception for todo domain errors
- `InvalidTaskTitleError`: Raised when a task title is invalid
- `TaskNotFoundError`: Raised when a task with specified ID is not found, includes the task_id in the exception
- `UpdateConflictError`: Raised when an update request has no fields to update

### Application Layer

#### src/application/protocols/repository_protocol.py
This file defines the abstract `TaskRepository` protocol which specifies the interface for task persistence operations. The protocol includes abstract methods:
- `save(task)`: Save a task to the repository
- `find_by_id(task_id)`: Find a task by its ID
- `find_all()`: Find all tasks in the repository
- `delete(task_id)`: Delete a task by its ID
- `next_id()`: Get the next available ID for a new task
Also includes the `RepositoryError` exception for repository operation failures.

#### src/application/dtos/task_dtos.py
This file contains all the Data Transfer Objects used in the application layer:
- `CreateTaskRequest`: Request DTO for creating a new task with title and optional description
- `UpdateTaskRequest`: Request DTO for updating an existing task with optional title and description fields
- `DeleteTaskRequest`: Request DTO for deleting a task with task ID field
- `ToggleCompleteRequest`: Request DTO for toggling task completion status with task ID and completion status
- `TaskResponse`: Response DTO for task information with id, title, description, completed, and created_at
- `TaskListResponse`: Response DTO for a list of tasks with count properties (total_count, completed_count, pending_count)
- `ErrorResponse`: Response DTO for error conditions with error_code, message, details, and task_id

#### src/application/services/todo_service.py
This file contains the `TodoService` application service that orchestrates all task operations. The service implements all required operations:
- `create_task()`: Creates a new task with validation and proper error handling
- `get_all_tasks()`: Retrieves all tasks from the repository
- `get_task_by_id()`: Retrieves a specific task by its ID with proper error handling
- `update_task()`: Updates a task with validation and error handling
- `delete_task()`: Deletes a task by its ID with proper error handling
- `toggle_task_completion()`: Toggles the completion status of a task with proper error handling
The service properly handles domain exceptions and ensures business rules are enforced.

### Infrastructure Layer

#### src/infrastructure/repositories/in_memory_task_repository.py
This file contains the `InMemoryTaskRepository` which is the concrete implementation of the TaskRepository protocol. It stores tasks in memory using a dictionary and includes:
- `_tasks`: Dictionary for storage of tasks with TaskId as key
- `_next_id_counter`: Counter for generating unique IDs
- Implementation of all required methods: save(), find_by_id(), find_all(), delete(), next_id()
- Proper handling of task storage and retrieval in memory

### Presentation Layer

#### src/presentation/console/console_io.py
This file contains the `ConsoleIO` class that handles console input and output operations. It provides:
- `get_input()`: Reads user input from the console
- `display_output()`: Displays a message to the console
- `display_error()`: Displays an error message to the console
- `display_menu()`: Displays the main menu options
- `display_task()`: Formats and displays a single task
- `display_tasks_list()`: Formats and displays a list of tasks
- `get_task_details()`: Gets task details from user input
- `get_task_id()`: Gets task ID from user input with validation
- `get_task_updates()`: Gets task update details from user input
- `confirm_action()`: Asks user to confirm an action

#### src/presentation/cli/commands/add_command.py
This file contains the `AddCommand` class that handles task creation. It:
- Initializes with service and console I/O dependencies
- Implements the execute() method to handle adding tasks
- Gets task details from user input
- Calls the TodoService to create the task
- Handles success and error cases appropriately

#### src/presentation/cli/commands/list_command.py
This file contains the `ListCommand` class that handles task listing. It:
- Initializes with service and console I/O dependencies
- Implements the execute() method to handle listing tasks
- Calls the TodoService to get all tasks
- Displays the tasks using console I/O formatting

#### src/presentation/cli/commands/update_command.py
This file contains the `UpdateCommand` class that handles task updates. It:
- Initializes with service and console I/O dependencies
- Implements the execute() method to handle updating tasks
- Gets task ID and update details from user input
- Calls the TodoService to update the task
- Handles success and error cases appropriately

#### src/presentation/cli/commands/complete_command.py
This file contains the `CompleteCommand` class that handles task completion toggling. It:
- Initializes with service and console I/O dependencies
- Implements the execute() method to handle completion status toggling
- Gets task ID and completion status from user input
- Calls the TodoService to toggle completion status
- Handles success and error cases appropriately

#### src/presentation/cli/commands/delete_command.py
This file contains the `DeleteCommand` class that handles task deletion. It:
- Initializes with service and console I/O dependencies
- Implements the execute() method to handle deleting tasks
- Gets task ID from user input and confirms deletion
- Calls the TodoService to delete the task
- Handles success and error cases appropriately

#### src/presentation/cli/cli_app.py
This file contains the `CliApp` class which is the main CLI application controller. It:
- Initializes with service and console I/O dependencies
- Sets up command handlers for all operations
- Implements the run() method with the main application loop
- Handles menu display, user input, command routing, and graceful exit
- Properly manages application flow and error handling

#### src/presentation/cli/main.py
This file contains the main entry point for the application. It:
- Imports all necessary components
- Defines the main() function that initializes repository, service, and console I/O
- Creates and runs the CLI application
- Allows the application to be run as a standalone script

### Testing Structure

#### tests/unit/domain/
Contains unit tests for domain entities and value objects:
- `test_task.py`: Tests all Task entity methods and business rules
- `test_task_id.py`: Tests TaskId value object validation and behavior

#### tests/unit/application/
Contains unit tests for application layer components:
- `test_todo_service.py`: Tests all TodoService methods with various scenarios
- `test_task_dtos.py`: Tests all DTOs and their methods

#### tests/unit/infrastructure/
Contains unit tests for infrastructure layer:
- `test_in_memory_repository.py`: Tests all repository methods with various scenarios

#### tests/unit/presentation/
Contains unit tests for presentation layer:
- Tests for CLI commands and console I/O

#### tests/contract/
Contains contract tests for verifying protocol implementations:
- `test_repository_protocol.py`: Tests that repository implementations follow the protocol

#### tests/integration/
Contains integration tests for verifying layer interactions:
- Tests for end-to-end application flows