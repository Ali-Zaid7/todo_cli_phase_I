"""
Unit tests for the TodoService.
"""
import pytest
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import (
    CreateTaskRequest,
    UpdateTaskRequest,
    DeleteTaskRequest,
    ToggleCompleteRequest
)
from src.application.protocols.repository_protocol import TaskRepository, RepositoryError
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.domain.exceptions.todo_exceptions import (
    InvalidTaskTitleError,
    TaskNotFoundError,
    UpdateConflictError
)
from src.infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


class TestTodoService:
    def setup_method(self):
        """Set up a fresh service and repository for each test."""
        self.repository = InMemoryTaskRepository()
        self.service = TodoService(self.repository)

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        request = CreateTaskRequest(title="Test task", description="Test description")

        response = self.service.create_task(request)

        assert response.title == "Test task"
        assert response.description == "Test description"
        assert response.completed is False
        assert response.id == 1  # First task should have ID 1

    def test_create_task_with_empty_title_raises_error(self):
        """Test that creating a task with empty title raises InvalidTaskTitleError."""
        request = CreateTaskRequest(title="")

        with pytest.raises(InvalidTaskTitleError, match="Title cannot be empty"):
            self.service.create_task(request)

    def test_create_task_with_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises InvalidTaskTitleError."""
        request = CreateTaskRequest(title="   ")

        with pytest.raises(InvalidTaskTitleError, match="Title cannot be empty"):
            self.service.create_task(request)

    def test_get_all_tasks_empty_repository(self):
        """Test getting all tasks from an empty repository."""
        response = self.service.get_all_tasks()

        assert len(response.tasks) == 0
        assert response.total_count == 0

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks from a repository with tasks."""
        # Create some tasks first
        create_request1 = CreateTaskRequest(title="Task 1")
        create_request2 = CreateTaskRequest(title="Task 2")
        self.service.create_task(create_request1)
        self.service.create_task(create_request2)

        response = self.service.get_all_tasks()

        assert len(response.tasks) == 2
        titles = [task.title for task in response.tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles

    def test_get_task_by_id_existing_task(self):
        """Test getting an existing task by ID."""
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)

        response = self.service.get_task_by_id(created_response.id)

        assert response.id == created_response.id
        assert response.title == "Test task"
        assert response.completed is False

    def test_get_task_by_id_non_existing_task_raises_error(self):
        """Test that getting a non-existing task by ID raises TaskNotFoundError."""
        with pytest.raises(TaskNotFoundError, match="Task with ID 999 not found"):
            self.service.get_task_by_id(999)

    def test_update_task_with_new_title(self):
        """Test updating a task with a new title."""
        # Create a task first
        create_request = CreateTaskRequest(title="Original task")
        created_response = self.service.create_task(create_request)

        # Update the task
        update_request = UpdateTaskRequest(task_id=created_response.id, title="Updated task")
        updated_response = self.service.update_task(update_request)

        assert updated_response.id == created_response.id
        assert updated_response.title == "Updated task"
        assert updated_response.completed is False

    def test_update_task_with_new_description(self):
        """Test updating a task with a new description."""
        # Create a task first
        create_request = CreateTaskRequest(title="Test task", description="Original description")
        created_response = self.service.create_task(create_request)

        # Update the task
        update_request = UpdateTaskRequest(task_id=created_response.id, description="Updated description")
        updated_response = self.service.update_task(update_request)

        assert updated_response.id == created_response.id
        assert updated_response.title == "Test task"
        assert updated_response.description == "Updated description"

    def test_update_task_with_both_title_and_description(self):
        """Test updating a task with both title and description."""
        # Create a task first
        create_request = CreateTaskRequest(title="Original task", description="Original description")
        created_response = self.service.create_task(create_request)

        # Update the task
        update_request = UpdateTaskRequest(
            task_id=created_response.id,
            title="Updated task",
            description="Updated description"
        )
        updated_response = self.service.update_task(update_request)

        assert updated_response.id == created_response.id
        assert updated_response.title == "Updated task"
        assert updated_response.description == "Updated description"

    def test_update_task_with_empty_title_raises_error(self):
        """Test that updating a task with empty title raises InvalidTaskTitleError."""
        # Create a task first
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)

        # Update the task with empty title
        update_request = UpdateTaskRequest(task_id=created_response.id, title="")

        with pytest.raises(InvalidTaskTitleError, match="Title cannot be empty"):
            self.service.update_task(update_request)

    def test_update_task_with_non_existing_id_raises_error(self):
        """Test that updating a non-existing task raises TaskNotFoundError."""
        update_request = UpdateTaskRequest(task_id=999, title="New title")

        with pytest.raises(TaskNotFoundError, match="Task with ID 999 not found"):
            self.service.update_task(update_request)

    def test_update_task_with_no_updates_raises_error(self):
        """Test that updating a task with no changes raises UpdateConflictError."""
        # Create a task first
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)

        # Update the task with no changes
        update_request = UpdateTaskRequest(task_id=created_response.id)

        with pytest.raises(UpdateConflictError, match="At least one field"):
            self.service.update_task(update_request)

    def test_delete_task_existing_task(self):
        """Test deleting an existing task."""
        # Create a task first
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)

        # Delete the task
        delete_request = DeleteTaskRequest(task_id=created_response.id)
        self.service.delete_task(delete_request)

        # Verify the task is gone
        with pytest.raises(TaskNotFoundError):
            self.service.get_task_by_id(created_response.id)

    def test_delete_task_non_existing_task_raises_error(self):
        """Test that deleting a non-existing task raises TaskNotFoundError."""
        delete_request = DeleteTaskRequest(task_id=999)

        with pytest.raises(TaskNotFoundError, match="Task with ID 999 not found"):
            self.service.delete_task(delete_request)

    def test_toggle_task_completion_to_complete(self):
        """Test toggling a task to complete status."""
        # Create a task first
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)
        assert created_response.completed is False

        # Toggle to complete
        toggle_request = ToggleCompleteRequest(task_id=created_response.id, complete=True)
        toggled_response = self.service.toggle_task_completion(toggle_request)

        assert toggled_response.id == created_response.id
        assert toggled_response.completed is True

    def test_toggle_task_completion_to_incomplete(self):
        """Test toggling a task to incomplete status."""
        # Create and complete a task first
        create_request = CreateTaskRequest(title="Test task")
        created_response = self.service.create_task(create_request)

        toggle_request = ToggleCompleteRequest(task_id=created_response.id, complete=True)
        completed_response = self.service.toggle_task_completion(toggle_request)
        assert completed_response.completed is True

        # Toggle to incomplete
        toggle_request = ToggleCompleteRequest(task_id=created_response.id, complete=False)
        toggled_response = self.service.toggle_task_completion(toggle_request)

        assert toggled_response.id == created_response.id
        assert toggled_response.completed is False

    def test_toggle_task_completion_non_existing_task_raises_error(self):
        """Test that toggling completion for a non-existing task raises TaskNotFoundError."""
        toggle_request = ToggleCompleteRequest(task_id=999, complete=True)

        with pytest.raises(TaskNotFoundError, match="Task with ID 999 not found"):
            self.service.toggle_task_completion(toggle_request)