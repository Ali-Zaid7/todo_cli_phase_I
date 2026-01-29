"""
Unit tests for the Task DTOs.
"""
from datetime import datetime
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


class TestCreateTaskRequest:
    def test_create_task_request_creation(self):
        """Test creating a CreateTaskRequest."""
        request = CreateTaskRequest(title="Test title", description="Test description")

        assert request.title == "Test title"
        assert request.description == "Test description"

    def test_create_task_request_optional_description(self):
        """Test creating a CreateTaskRequest with optional description."""
        request = CreateTaskRequest(title="Test title")

        assert request.title == "Test title"
        assert request.description is None


class TestUpdateTaskRequest:
    def test_update_task_request_creation(self):
        """Test creating an UpdateTaskRequest with all fields."""
        request = UpdateTaskRequest(task_id=1, title="New title", description="New description")

        assert request.task_id == 1
        assert request.title == "New title"
        assert request.description == "New description"

    def test_update_task_request_partial_fields(self):
        """Test creating an UpdateTaskRequest with partial fields."""
        request = UpdateTaskRequest(task_id=1, title="New title")

        assert request.task_id == 1
        assert request.title == "New title"
        assert request.description is None

    def test_update_task_request_has_updates_true(self):
        """Test has_updates returns True when fields are provided."""
        request = UpdateTaskRequest(task_id=1, title="New title")

        assert request.has_updates() is True

    def test_update_task_request_has_updates_false(self):
        """Test has_updates returns False when no fields are provided."""
        request = UpdateTaskRequest(task_id=1)

        assert request.has_updates() is False


class TestDeleteTaskRequest:
    def test_delete_task_request_creation(self):
        """Test creating a DeleteTaskRequest."""
        request = DeleteTaskRequest(task_id=1)

        assert request.task_id == 1


class TestToggleCompleteRequest:
    def test_toggle_complete_request_creation_complete(self):
        """Test creating a ToggleCompleteRequest to mark complete."""
        request = ToggleCompleteRequest(task_id=1, complete=True)

        assert request.task_id == 1
        assert request.complete is True

    def test_toggle_complete_request_creation_incomplete(self):
        """Test creating a ToggleCompleteRequest to mark incomplete."""
        request = ToggleCompleteRequest(task_id=1, complete=False)

        assert request.task_id == 1
        assert request.complete is False


class TestTaskResponse:
    def test_task_response_from_entity(self):
        """Test creating a TaskResponse from a Task entity."""
        task_id = TaskId(1)
        created_at = datetime(2026, 1, 10, 10, 0, 0)
        task = Task(
            id=task_id,
            title="Test title",
            description="Test description",
            completed=True,
            created_at=created_at
        )

        response = TaskResponse.from_entity(task)

        assert response.id == 1
        assert response.title == "Test title"
        assert response.description == "Test description"
        assert response.completed is True
        assert response.created_at == created_at

    def test_task_response_creation(self):
        """Test creating a TaskResponse directly."""
        created_at = datetime(2026, 1, 10, 10, 0, 0)
        response = TaskResponse(
            id=1,
            title="Test title",
            description="Test description",
            completed=True,
            created_at=created_at
        )

        assert response.id == 1
        assert response.title == "Test title"
        assert response.description == "Test description"
        assert response.completed is True
        assert response.created_at == created_at


class TestTaskListResponse:
    def test_task_list_response_from_tasks(self):
        """Test creating a TaskListResponse from a list of Task entities."""
        task_id1 = TaskId(1)
        task_id2 = TaskId(2)
        task1 = Task(id=task_id1, title="Task 1", completed=False)
        task2 = Task(id=task_id2, title="Task 2", completed=True)

        response = TaskListResponse.from_tasks([task1, task2])

        assert len(response.tasks) == 2
        assert response.tasks[0].title == "Task 1"
        assert response.tasks[0].completed is False
        assert response.tasks[1].title == "Task 2"
        assert response.tasks[1].completed is True

    def test_task_list_response_counts(self):
        """Test the count properties of TaskListResponse."""
        task_id1 = TaskId(1)
        task_id2 = TaskId(2)
        task_id3 = TaskId(3)
        task1 = Task(id=task_id1, title="Task 1", completed=False)  # pending
        task2 = Task(id=task_id2, title="Task 2", completed=True)   # completed
        task3 = Task(id=task_id3, title="Task 3", completed=True)   # completed

        response = TaskListResponse.from_tasks([task1, task2, task3])

        assert response.total_count == 3
        assert response.completed_count == 2
        assert response.pending_count == 1

    def test_task_list_response_empty_list(self):
        """Test TaskListResponse with empty list."""
        response = TaskListResponse.from_tasks([])

        assert len(response.tasks) == 0
        assert response.total_count == 0
        assert response.completed_count == 0
        assert response.pending_count == 0