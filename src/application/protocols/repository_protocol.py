"""
Abstract repository protocol for task persistence operations.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId


class TaskRepository(ABC):
    """
    Protocol defining the interface for task persistence operations.
    """

    @abstractmethod
    def save(self, task: Task) -> Task:
        """
        Save a task to the repository.

        Args:
            task: The task to save

        Returns:
            The saved task with any updates (e.g., new ID assignment)

        Raises:
            RepositoryError: If save operation fails
        """
        pass

    @abstractmethod
    def find_by_id(self, task_id: TaskId) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            The task if found, None otherwise
        """
        pass

    @abstractmethod
    def find_all(self) -> List[Task]:
        """
        Find all tasks in the repository.

        Returns:
            List of all tasks
        """
        pass

    @abstractmethod
    def delete(self, task_id: TaskId) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        pass

    @abstractmethod
    def next_id(self) -> TaskId:
        """
        Get the next available ID for a new task.

        Returns:
            Next available TaskId
        """
        pass


class RepositoryError(Exception):
    """Raised when repository operations fail."""
    pass