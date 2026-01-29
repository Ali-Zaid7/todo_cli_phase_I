"""
Task domain entity representing a todo item with core business attributes and validation rules.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from .task_id import TaskId


@dataclass(frozen=True)
class Task:
    """
    Domain entity representing a todo task.

    Business Rules:
    - ID must be unique within session
    - Title cannot be empty or whitespace-only
    - Created timestamp is immutable
    - Status can be toggled between complete/incomplete
    """
    id: TaskId
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Validate business rules after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")

        # Set created_at if not provided
        if self.created_at is None:
            # We need to use object.__setattr__ to modify frozen dataclass
            object.__setattr__(self, 'created_at', datetime.now())

    def complete(self) -> 'Task':
        """Return a new Task instance with completed status set to True."""
        return Task(
            id=self.id,
            title=self.title,
            description=self.description,
            completed=True,
            created_at=self.created_at
        )

    def incomplete(self) -> 'Task':
        """Return a new Task instance with completed status set to False."""
        return Task(
            id=self.id,
            title=self.title,
            description=self.description,
            completed=False,
            created_at=self.created_at
        )

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> 'Task':
        """Return a new Task instance with updated attributes."""
        new_title = title if title is not None else self.title
        new_description = description if description is not None else self.description

        # Validate title if provided
        if title is not None and (not title or not title.strip()):
            raise ValueError("Task title cannot be empty or whitespace-only")

        return Task(
            id=self.id,
            title=new_title,
            description=new_description,
            completed=self.completed,
            created_at=self.created_at
        )