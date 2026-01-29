"""
Custom domain exceptions for the Todo application.
"""


class TodoDomainError(Exception):
    """Base exception for todo domain errors."""
    pass


class InvalidTaskTitleError(TodoDomainError):
    """Raised when a task title is invalid."""
    pass


class TaskNotFoundError(TodoDomainError):
    """Raised when a task with specified ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class UpdateConflictError(TodoDomainError):
    """Raised when an update request has no fields to update."""
    pass