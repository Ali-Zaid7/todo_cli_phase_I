"""
TaskId value object representing a unique identifier for tasks.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class TaskId:
    """
    Value object representing a unique identifier for tasks.

    Business Rules:
    - Value must be positive (> 0)
    - Value is immutable after creation
    """
    value: int

    def __post_init__(self) -> None:
        """Validate that the value is positive."""
        if self.value <= 0:
            raise ValueError("TaskId must be positive")

    def __int__(self) -> int:
        """Return the integer value of the TaskId."""
        return self.value