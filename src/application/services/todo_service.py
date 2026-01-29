"""
Main Todo service orchestrating operations for the application layer.
"""
from typing import Optional
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.application.dtos.task_dtos import (
    CreateTaskRequest,
    UpdateTaskRequest,
    DeleteTaskRequest,
    ToggleCompleteRequest,
    TaskResponse,
    TaskListResponse
)
from src.application.protocols.repository_protocol import TaskRepository
from src.domain.exceptions.todo_exceptions import (
    InvalidTaskTitleError,
    TaskNotFoundError,
    UpdateConflictError
)


class TodoService:
    """
    Application service for managing todo tasks with all required operations.
    """

    def __init__(self, repository: TaskRepository) -> None:
        """
        Initialize the TodoService with a repository dependency.

        Args:
            repository: The task repository implementation to use
        """
        self._repository = repository

    def create_task(self, request: CreateTaskRequest) -> TaskResponse:
        """
        Create a new task with the provided request data.

        Args:
            request: The request containing title and optional description

        Returns:
            TaskResponse with the created task details

        Raises:
            InvalidTaskTitleError: If the title is empty or whitespace-only
        """
        # Validate title
        if not request.title or not request.title.strip():
            raise InvalidTaskTitleError("Title cannot be empty")

        # Create domain entity
        task = Task(
            id=self._repository.next_id(),
            title=request.title.strip(),
            description=request.description,
            completed=False
        )

        # Save and return
        saved = self._repository.save(task)
        return TaskResponse.from_entity(saved)

    def get_all_tasks(self) -> TaskListResponse:
        """
        Get all tasks in the repository.

        Returns:
            TaskListResponse with all tasks
        """
        tasks = self._repository.find_all()
        return TaskListResponse.from_tasks(tasks)

    def get_task_by_id(self, task_id: int) -> TaskResponse:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            TaskResponse with the task details

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        task = self._repository.find_by_id(TaskId(task_id))
        if task is None:
            raise TaskNotFoundError(task_id)

        return TaskResponse.from_entity(task)

    def update_task(self, request: UpdateTaskRequest) -> TaskResponse:
        """
        Update a task with the provided request data.

        Args:
            request: The request containing task ID and optional fields to update

        Returns:
            TaskResponse with the updated task details

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            InvalidTaskTitleError: If the title is empty or whitespace-only
            UpdateConflictError: If no fields are provided for update
        """
        # Check if any updates are provided
        if not request.has_updates():
            raise UpdateConflictError("At least one field (title or description) must be provided for update")

        # Validate title if provided
        if request.title is not None and (not request.title or not request.title.strip()):
            raise InvalidTaskTitleError("Title cannot be empty")

        # Find existing task
        existing_task = self._repository.find_by_id(TaskId(request.task_id))
        if existing_task is None:
            raise TaskNotFoundError(request.task_id)

        # Apply updates
        updated_task = existing_task.update(
            title=request.title.strip() if request.title else None,
            description=request.description
        )

        # Save and return
        saved = self._repository.save(updated_task)
        return TaskResponse.from_entity(saved)

    def delete_task(self, request: DeleteTaskRequest) -> None:
        """
        Delete a task by its ID.

        Args:
            request: The request containing the task ID to delete

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        success = self._repository.delete(TaskId(request.task_id))
        if not success:
            raise TaskNotFoundError(request.task_id)

    def toggle_task_completion(self, request: ToggleCompleteRequest) -> TaskResponse:
        """
        Toggle the completion status of a task.

        Args:
            request: The request containing task ID and completion status

        Returns:
            TaskResponse with the updated task details

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        # Find existing task
        existing_task = self._repository.find_by_id(TaskId(request.task_id))
        if existing_task is None:
            raise TaskNotFoundError(request.task_id)

        # Toggle completion status
        if request.complete:
            updated_task = existing_task.complete()
        else:
            updated_task = existing_task.incomplete()

        # Save and return
        saved = self._repository.save(updated_task)
        return TaskResponse.from_entity(saved)