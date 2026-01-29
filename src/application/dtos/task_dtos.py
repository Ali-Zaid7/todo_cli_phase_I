"""
Data Transfer Objects for the Todo application service layer.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId


@dataclass
class CreateTaskRequest:
    """
    Request DTO for creating a new task.

    Validation:
    - title is required and cannot be empty/whitespace
    - description is optional
    """
    title: str
    description: Optional[str] = None


@dataclass
class UpdateTaskRequest:
    """
    Request DTO for updating an existing task.

    Validation:
    - At least one field (title or description) must be provided
    - title cannot be empty/whitespace if provided
    """
    task_id: int
    title: Optional[str] = None
    description: Optional[str] = None

    def has_updates(self) -> bool:
        """Check if any update fields are provided."""
        return self.title is not None or self.description is not None


@dataclass
class DeleteTaskRequest:
    """
    Request DTO for deleting a task.
    """
    task_id: int


@dataclass
class ToggleCompleteRequest:
    """
    Request DTO for toggling task completion status.
    """
    task_id: int
    complete: bool  # True to mark complete, False to mark incomplete


@dataclass
class TaskResponse:
    """
    Response DTO for task information.
    """
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime

    @classmethod
    def from_entity(cls, task: Task) -> 'TaskResponse':
        """Create a TaskResponse from a Task entity."""
        return cls(
            id=task.id.value,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at
        )


@dataclass
class TaskListResponse:
    """
    Response DTO for a list of tasks.
    """
    tasks: List[TaskResponse]

    @classmethod
    def from_tasks(cls, tasks: List[Task]) -> 'TaskListResponse':
        """Create a TaskListResponse from a list of Task entities."""
        task_responses = [TaskResponse.from_entity(task) for task in tasks]
        return cls(tasks=task_responses)

    @property
    def completed_count(self) -> int:
        """Count of completed tasks."""
        return sum(1 for task in self.tasks if task.completed)

    @property
    def total_count(self) -> int:
        """Total count of tasks."""
        return len(self.tasks)

    @property
    def pending_count(self) -> int:
        """Count of pending (incomplete) tasks."""
        return self.total_count - self.completed_count


@dataclass
class ErrorResponse:
    """
    Response DTO for error conditions.
    """
    error_code: str
    message: str
    details: Optional[str] = None
    task_id: Optional[int] = None