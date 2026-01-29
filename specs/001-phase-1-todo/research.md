# Research: Phase I In-Memory Todo Application

**Created**: 2026-01-10
**Purpose**: Technology choices and architectural decisions for Phase I

## Overview

This document consolidates research findings for implementing a clean, layered Python console application that serves as foundational architecture for future evolution into web, AI-powered, and Kubernetes-deployed phases.

## Technology Decisions

### Python 3.13+

**Decision**: Python 3.13 as the implementation language

**Rationale**:
- Industry-standard for education and production
- Excellent typing support for clean architecture
- Rich ecosystem for testing (pytest), linting (ruff), and formatting
- Native dataclasses simplify domain model implementation
- Strong async support for future web/API phases
- UV package manager provides fast, modern dependency management

**Alternatives considered**:
- **Rust**: Better performance and memory safety, but steeper learning curve for educational context
- **TypeScript**: Excellent for web but less suitable for console-first educational prototype
- **Go**: Good for cloud-native, but more verbose for rapid prototyping

---

### UV Package Manager

**Decision**: Use uv for dependency management and project setup

**Rationale**:
- Extremely fast dependency resolution and installation (10-100x faster than pip)
- Lock file support for reproducible builds
- Native support for Python 3.13
- Replaces pip, pip-tools, and virtualenv with unified workflow
- Future-proof for web deployment (uv can manage build and packaging)

**Alternatives considered**:
- **pip + venv**: Standard but slower, no lock file guarantees
- **poetry**: Mature tool but slower than uv
- **conda**: Heavyweight, overkill for single Python project

---

### Clean Architecture with Three Layers

**Decision**: Domain-Driven Design (DDD) with clean architecture layers

**Rationale**:
- Separation of concerns enables independent evolution of each layer
- Domain layer remains unchanged across all phases (I-V)
- Application layer provides stable API for all interfaces (CLI, REST, MCP, events)
- Interface layer can be swapped or added without touching core logic
- Aligns with constitutional requirements (Domain First Law, Interface Adapter Law)

**Alternatives considered**:
- **Monolithic CLI script**: Fast for prototype but violates Constitution (business logic in CLI)
- **MVC pattern**: Good for web but less clear for console/domain separation
- **Hexagonal Architecture**: Over-engineered for single-user in-memory app

---

### In-Memory Repository Pattern

**Decision**: Repository abstraction with in-memory implementation

**Rationale**:
- Provides clear contract (interface) that can be swapped for PostgreSQL in Phase V
- Encapsulates state management in single location
- Easy to test (mockable interface)
- Follows State Ownership Law from Constitution
- Zero operational overhead for Phase I

**Alternatives considered**:
- **Global variable**: Violates State Ownership Law, untestable
- **File persistence**: Out of scope per specification
- **SQLite database**: Overkill, violates in-memory only constraint

---

### Dataclasses for Domain Models

**Decision**: Use Python dataclasses for domain entities

**Rationale**:
- Zero boilerplate for entity definitions
- Built-in `@dataclass` decorator handles `__init__`, `__repr__`, equality
- Type hints support clean architecture patterns
- Immutable via `frozen=True` when appropriate
- Compatible with Pydantic for validation in future phases

**Alternatives considered**:
- **Pydantic models**: Excellent for API validation but adds dependency for Phase I
- **NamedTuple**: Too restrictive for mutable entities
- **Custom classes**: More control but unnecessary boilerplate

---

### Pytest for Testing

**Decision**: Use pytest for all testing (unit, integration, contract)

**Rationale**:
- Industry standard for Python testing
- Fixtures simplify test setup/teardown
- Parametrized tests for edge cases
- Coverage measurement support
- Easy to run subsets (unit vs integration vs contract)
- Fast test discovery and execution

**Alternatives considered**:
- **unittest**: Built-in but more verbose, less powerful
- **nose**: Deprecated, unmaintained

---

### CLI Menu-Driven Execution Model

**Decision**: Continuous REPL-style application with menu-driven command dispatcher

**Rationale**:
- Aligns with Session Continuity Requirement (single running process)
- User can perform multiple operations in sequence
- State persists in memory across operations
- Natural evolution to web sessions and AI tool usage
- More educational value than one-command-per-execution scripts

**Alternatives considered**:
- **Command-line arguments per execution**: Violates Session Continuity Requirement
- **Interactive prompts without menu**: Less discoverable, poor user experience

---

## Architectural Patterns

### Repository Pattern

**Decision**: Interface-based repository with in-memory implementation

**Structure**:
```python
# Interface (src/application/repository.py)
class TaskRepository(Protocol):
    def save(self, task: Task) -> Task: ...
    def find_by_id(self, task_id: TaskId) -> Task | None: ...
    def find_all(self) -> list[Task]: ...
    def delete(self, task_id: TaskId) -> None: ...
    def next_id(self) -> TaskId: ...

# Implementation (src/application/repository.py)
class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: dict[TaskId, Task] = {}
        self._next_id: int = 1
```

**Rationale**: Clear contract enables swap to PostgreSQL in Phase V without changing application logic

---

### Data Transfer Objects (DTOs)

**Decision**: Separate request/response DTOs from domain entities

**Structure**:
```python
# Requests (input to application layer)
@dataclass
class CreateTaskRequest:
    title: str
    description: str | None = None

@dataclass
class UpdateTaskRequest:
    title: str | None = None
    description: str | None = None

# Responses (output from application layer)
@dataclass
class TaskResponse:
    id: int
    title: str
    description: str | None
    completed: bool
```

**Rationale**: Decouples interface layer from domain entities, enables flexible output formats (CLI, JSON, etc.)

---

### Service Layer Pattern

**Decision**: Application services as use case orchestrators

**Structure**:
```python
# src/application/services.py
class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def create_task(self, request: CreateTaskRequest) -> TaskResponse:
        # Validate title
        if not request.title or not request.title.strip():
            raise InvalidTaskTitle("Title cannot be empty")
        # Create domain entity
        task = Task(
            id=self._repository.next_id(),
            title=request.title,
            description=request.description,
            completed=False
        )
        # Save and return
        saved = self._repository.save(task)
        return TaskResponse.from_entity(saved)
```

**Rationale**: Encapsulates business logic workflows, provides clear API for interfaces

---

### Command Dispatcher Pattern

**Decision**: Central command dispatcher routes user actions to services

**Structure**:
```python
# src/interfaces/cli.py
class CommandDispatcher:
    def __init__(self, service: TaskService, presenter: TaskPresenter) -> None:
        self._service = service
        self._presenter = presenter

    def dispatch(self, command: str, args: list[str]) -> None:
        if command == "add":
            self._handle_add(args)
        elif command == "list":
            self._handle_list()
        # ... other commands
        else:
            print(f"Unknown command: {command}")
```

**Rationale**: Single entry point for all CLI operations, easy to extend with new commands

---

## Phase II-V Readiness

### REST API Readiness (Phase II)

The application layer services are designed for direct mapping to REST endpoints:

| Service Method | HTTP Endpoint | Method |
|--------------|----------------|--------|
| `create_task()` | `/tasks` | POST |
| `update_task()` | `/tasks/{id}` | PUT |
| `delete_task()` | `/tasks/{id}` | DELETE |
| `view_tasks()` | `/tasks` | GET |
| `toggle_complete()` | `/tasks/{id}/complete` | PATCH |

DTOs provide ready-to-use schemas for request/response validation with Pydantic in Phase II.

---

### MCP Tool Readiness (Phase III)

The application layer services are designed for direct exposure as MCP tools:

| Service Method | MCP Tool | Schema |
|--------------|-----------|--------|
| `create_task()` | `create_task` | `{title: string, description?: string}` |
| `update_task()` | `update_task` | `{id: number, title?: string, description?: string}` |
| `delete_task()` | `delete_task` | `{id: number}` |
| `view_tasks()` | `list_tasks` | `{}` |
| `toggle_complete()` | `toggle_task_complete` | `{id: number}` |

Tool descriptions and schemas can be generated from DTO definitions.

---

### Event-Driven Readiness (Phase V)

The repository abstraction enables event publication on state changes:

| Operation | Event | Payload |
|-----------|-------|---------|
| Create task | `TaskCreated` | `{id, title, description, completed}` |
| Update task | `TaskUpdated` | `{id, title, description, completed}` |
| Delete task | `TaskDeleted` | `{id}` |
| Complete task | `TaskCompleted` | `{id}` |
| Reopen task | `TaskReopened` | `{id}` |

Event publishers can be added to repository methods without changing domain or application logic.

---

## Best Practices Applied

### Clean Code Principles

1. **Single Responsibility**: Each class has one reason to change
2. **Open/Closed**: Open for extension, closed for modification (repository interface)
3. **Liskov Substitution**: InMemoryTaskRepository is substitutable for any TaskRepository
4. **Interface Segregation**: Small, focused interfaces (no god interfaces)
5. **Dependency Inversion**: Application depends on repository interface, not implementation

---

### SOLID for Layered Architecture

1. **Domain Layer**: No dependencies (pure Python business logic)
2. **Application Layer**: Depends only on Domain (repository protocol uses domain types)
3. **Interface Layer**: Depends only on Application (no domain knowledge)

---

### Type Hints Throughout

All functions and methods include type hints for:
- IDE autocomplete support
- Static type checking with mypy
- Self-documenting code
- Early error detection

---

## Performance Considerations

### In-Memory Operations

**Target**: <1 second for operations on up to 100 tasks

**Analysis**:
- Dictionary lookups (O(1)) for find operations
- List comprehensions for filtering
- No I/O or network latency
- Python dataclasses are lightweight

**Result**: Target is easily achievable with proper implementation.

---

## Security Considerations

### Phase I (In-Memory)

- Input validation for task titles (non-empty, trimmed)
- No injection vulnerabilities (no SQL, no template rendering)
- No authentication required (single-user scope)

### Future Phases

- Repository interface supports adding user_id in Phase II
- Validation logic can be extended without changing core flow
- Service layer provides natural extension point for authorization

---

## Risk Analysis

### Low Risk

- Python ecosystem maturity
- Well-understood patterns (repository, service, dispatcher)
- Simple data model (Task entity)

### Medium Risk

- Maintaining strict layer separation during implementation
- Ensuring no business logic leaks into CLI layer

### Mitigation

- Clear module boundaries in code organization
- Test each layer independently (unit tests)
- Integration tests validate end-to-end flows

---

## Conclusion

All technology choices align with:
1. Constitutional requirements (Domain First, Interface Adapter, State Ownership)
2. Future phase evolution (II: Web, III: MCP, V: Events)
3. Educational goals (clean code, layered architecture)
4. Performance constraints (<1 second operations)
5. Single-user, in-memory scope for Phase I

No NEEDS CLARIFICATION items remain. Design is ready for implementation.
