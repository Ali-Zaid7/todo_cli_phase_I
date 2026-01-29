"""
Concrete in-memory repository implementation for task storage.
"""
from typing import List, Optional
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.application.protocols.repository_protocol import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    """
    Concrete in-memory implementation of the TaskRepository protocol.
    """

    def __init__(self) -> None:
        """Initialize the in-memory repository with empty storage."""
        self._tasks: dict[TaskId, Task] = {}
        self._next_id_counter: int = 1

    def save(self, task: Task) -> Task:
        """
        Save a task to the in-memory storage.

        Args:
            task: The task to save

        Returns:
            The saved task
        """
        self._tasks[task.id] = task
        return task

    def find_by_id(self, task_id: TaskId) -> Optional[Task]:
        """
        Find a task by its ID in the in-memory storage.

        Args:
            task_id: The ID of the task to find

        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def find_all(self) -> List[Task]:
        """
        Find all tasks in the in-memory storage.

        Returns:
            List of all tasks
        """
        return list(self._tasks.values())

    def delete(self, task_id: TaskId) -> bool:
        """
        Delete a task by its ID from the in-memory storage.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def next_id(self) -> TaskId:
        """
        Get the next available ID for a new task.

        Returns:
            Next available TaskId
        """
        next_id = TaskId(self._next_id_counter)
        self._next_id_counter += 1
        return next_id