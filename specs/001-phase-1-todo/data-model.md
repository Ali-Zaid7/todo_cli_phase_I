# Data Model: Phase I In-Memory Todo Application

**Created**: 2026-01-10
**Purpose**: Define domain entities, value objects, and validation rules for Todo system

## Overview

The data model for Phase I consists of a single core entity (Task) and supporting value objects that encapsulate business rules. All domain logic is independent of interface, storage, and infrastructure concerns, ensuring clean evolution through future phases.

---

## Domain Entities

### Task

**Purpose**: Represents a todo item with all required attributes and business invariants.

**Attributes**:
- `id: TaskId` - Unique identifier (system-generated, read-only)
- `title: str` - Task title (required, non-empty, trimmed)
- `description: str | None` - Optional task description (nullable)
- `completed: bool` - Completion status (default: False)

**Business Rules**:
1. **Title Invariant**: Title must be non-empty string after stripping whitespace
2. **ID Immutability**: Task ID cannot be changed after creation
3. **Default Status**: New tasks are always created with `completed=False`
4. **Title Length**: No explicit limit, but reasonable UI constraints (e.g., < 1000 characters)

**State Transitions**:
```
Created (completed=False)
    ↓
[Toggle Complete]
    ↓
Completed (completed=True)
    ↓
[Toggle Complete]
    ↓
Completed (completed=False)
```

**Example**:
```python
task = Task(
    id=TaskId(1),
    title="Buy groceries",
    description="Milk, eggs, bread",
    completed=False
)
```

---

## Value Objects

### TaskId

**Purpose**: Strongly-typed identifier for tasks to prevent misuse and ensure type safety.

**Backing Type**: `int` (simple integer for Phase I)

**Constraints**:
- Must be positive (> 0)
- System-generated (not user-assigned)
- Unique within a session

**Validation**:
```python
def __post_init__(self) -> None:
    if self.value <= 0:
        raise ValueError("TaskId must be positive")
```

**Future Evolution**: In Phase II+, may evolve to include user_id for multi-user support.

---

### CompletionStatus

**Purpose**: Encapsulate task completion state with clear semantics.

**Backing Type**: `bool`

**Valid States**:
- `True` = Task is complete
- `False` = Task is incomplete (default)

**Operations**:
- `toggle()` - Flips between complete/incomplete states

**Example**:
```python
status = CompletionStatus(False)
status.toggle()  # Returns CompletionStatus(True)
status.toggle()  # Returns CompletionStatus(False)
```

---

## Entity Relationships

### TaskList

**Purpose**: Logical collection of all tasks in a session.

**Type**: `list[Task]` (maintained by InMemoryTaskRepository)

**Characteristics**:
- Unordered collection (can be sorted by ID for display)
- No relationship to other entities (single-user Phase I)
- Session-scoped (lost on application exit)

**Relationships**:
```
TaskList (1) ---- contains ----> Task (*)
```

---

## Validation Rules

### Task Title Validation

**Rule FR-015**: System MUST prevent task creation when title is empty or contains only whitespace.

**Implementation**:
```python
def validate_title(title: str) -> str:
    """Validate and normalize task title."""
    if not title or not title.strip():
        raise InvalidTaskTitle("Title cannot be empty")
    return title.strip()
```

**Edge Cases**:
- Empty string `""` → **FAIL**
- Whitespace only `"   "` → **FAIL**
- Valid text `"Buy groceries"` → **PASS**
- Special characters `"Buy groceries @ store!"` → **PASS**
- Very long text (>1000 chars) → **PASS** (but may have UI issues)

---

### Task ID Validation

**Rule FR-008, FR-010, FR-012**: System MUST validate that a task exists before allowing update, delete, or status toggle operations.

**Implementation**:
```python
def validate_task_exists(task: Task | None, task_id: TaskId) -> Task:
    """Validate that task exists before operation."""
    if task is None:
        raise TaskNotFound(f"Task with ID {task_id.value} not found")
    return task
```

**Error Handling**:
- Non-existent ID → Raise `TaskNotFound` exception
- Display user-friendly error message: `"Task with ID 999 not found"`

---

## Data Transfer Objects (DTOs)

### Request DTOs (Input to Application Layer)

#### CreateTaskRequest

**Purpose**: Encapsulate input for task creation.

**Fields**:
- `title: str` - Required task title
- `description: str | None` - Optional description

**Validation**:
- Title cannot be empty or whitespace (FR-015)
- Description can be `None` or any string

---

#### UpdateTaskRequest

**Purpose**: Encapsulate input for task update.

**Fields**:
- `task_id: TaskId` - ID of task to update
- `title: str | None` - New title (optional)
- `description: str | None` - New description (optional)

**Validation**:
- At least one of `title` or `description` must be provided
- If `title` provided, cannot be empty or whitespace
- Task must exist (FR-008)

---

#### DeleteTaskRequest

**Purpose**: Encapsulate input for task deletion.

**Fields**:
- `task_id: TaskId` - ID of task to delete

**Validation**:
- Task must exist (FR-010)

---

#### ToggleCompleteRequest

**Purpose**: Encapsulate input for completion status toggle.

**Fields**:
- `task_id: TaskId` - ID of task to toggle

**Validation**:
- Task must exist (FR-012)

---

### Response DTOs (Output from Application Layer)

#### TaskResponse

**Purpose**: Encapsulate task data for display or API response.

**Fields**:
- `id: int` - Task ID
- `title: str` - Task title
- `description: str | None` - Task description
- `completed: bool` - Completion status

**Usage**:
- CLI: Passed to presenter for console formatting
- Phase II (API): Serialized to JSON for REST response
- Phase III (MCP): Serialized to JSON for AI tool output

**Conversion**:
```python
@classmethod
def from_entity(cls, task: Task) -> "TaskResponse":
    """Create response DTO from domain entity."""
    return cls(
        id=task.id.value,
        title=task.title,
        description=task.description,
        completed=task.completed
    )
```

---

#### TaskListResponse

**Purpose**: Encapsulate collection of tasks for display.

**Fields**:
- `tasks: list[TaskResponse]` - List of task responses

**Usage**:
- CLI: Passed to presenter for list formatting
- Phase II (API): Serialized to JSON array for REST response
- Phase III (MCP): Serialized to JSON array for AI tool output

---

## Domain Exceptions

### InvalidTaskTitle

**Raised When**: Task title is empty or contains only whitespace.

**Message**: "Title cannot be empty"

**Recovery**: User must provide a non-empty title.

---

### TaskNotFound

**Raised When**: Task with specified ID does not exist in repository.

**Message**: "Task with ID {task_id} not found"

**Recovery**: User must provide a valid task ID or check task list.

---

### UpdateConflict

**Raised When**: Update request has no fields to update.

**Message**: "At least one field (title or description) must be provided for update"

**Recovery**: User must provide at least one field to update.

---

## In-Memory Storage Model

### InMemoryTaskRepository Internal Structure

**Purpose**: Describe how tasks are stored in memory for Phase I.

**Implementation**:
```python
class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: dict[TaskId, Task] = {}
        self._next_id: int = 1
```

**Characteristics**:
- Dictionary for O(1) lookup by ID
- Integer counter for sequential ID generation
- Thread-unsafe (single-user, single-threaded Phase I)
- Lost on application exit

---

## Future Phase Evolution

### Phase II: Web Application

**Changes to Data Model**:
- Add `user_id: int | None` to `Task` entity (for multi-user support)
- Add `created_at: datetime` and `updated_at: datetime` timestamps
- DTOs remain compatible (add new fields with defaults)

**Storage Evolution**:
- Replace `InMemoryTaskRepository` with `PostgreSQLTaskRepository`
- Repository interface unchanged (`TaskRepository` protocol)
- Domain entity logic unchanged

---

### Phase III: AI Chatbot with MCP

**No Data Model Changes**:
- Domain entities and DTOs remain unchanged
- MCP tools use existing `TaskResponse` for output
- Existing validation rules apply to AI tool inputs

---

### Phase V: Event-Driven Cloud Deployment

**Changes to Data Model**:
- Add `version: int` to `Task` entity (for optimistic concurrency)
- Add `user_id: int` (mandatory, not optional)
- Add `created_at`, `updated_at` timestamps

**Storage Evolution**:
- `PostgreSQLTaskRepository` with proper indexing
- Repository interface unchanged
- Domain entity logic unchanged (new fields only)

---

## Summary

The Phase I data model provides:
1. **Single core entity** (Task) with clear business rules
2. **Strongly-typed value objects** (TaskId, CompletionStatus) for safety
3. **Request/response DTOs** decoupled from domain entities
4. **Clear validation rules** derived from functional requirements
5. **Repository interface** enabling seamless storage evolution
6. **Zero blocking changes** for future phases (II-V)

All domain logic is encapsulated in `src/domain/` layer with no dependencies on application, interface, or infrastructure layers, ensuring clean evolution through all future phases.
