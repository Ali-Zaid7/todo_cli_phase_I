"""
Unit tests for the Task domain entity.
"""
import pytest
from datetime import datetime
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.domain.exceptions.todo_exceptions import InvalidTaskTitleError


class TestTask:
    def test_task_creation_with_valid_data(self):
        """Test creating a task with valid data."""
        task_id = TaskId(1)
        task = Task(
            id=task_id,
            title="Test task",
            description="Test description",
            completed=False
        )

        assert task.id == task_id
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_empty_title_raises_error(self):
        """Test that creating a task with empty title raises ValueError."""
        task_id = TaskId(1)

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(
                id=task_id,
                title="",
                description="Test description"
            )

    def test_task_creation_with_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        task_id = TaskId(1)

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            Task(
                id=task_id,
                title="   ",
                description="Test description"
            )

    def test_task_complete_method_creates_new_task_with_completed_status(self):
        """Test that complete() method returns a new task with completed status."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Test task",
            completed=False
        )

        completed_task = original_task.complete()

        assert completed_task.id == original_task.id
        assert completed_task.title == original_task.title
        assert completed_task.completed is True
        assert completed_task.description == original_task.description

    def test_task_incomplete_method_creates_new_task_with_incomplete_status(self):
        """Test that incomplete() method returns a new task with incomplete status."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Test task",
            completed=True
        )

        incomplete_task = original_task.incomplete()

        assert incomplete_task.id == original_task.id
        assert incomplete_task.title == original_task.title
        assert incomplete_task.completed is False
        assert incomplete_task.description == original_task.description

    def test_task_update_method_creates_new_task_with_updated_title(self):
        """Test that update() method returns a new task with updated title."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Original title",
            description="Original description",
            completed=False
        )

        updated_task = original_task.update(title="Updated title")

        assert updated_task.id == original_task.id
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Original description"
        assert updated_task.completed is False

    def test_task_update_method_creates_new_task_with_updated_description(self):
        """Test that update() method returns a new task with updated description."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Original title",
            description="Original description",
            completed=False
        )

        updated_task = original_task.update(description="Updated description")

        assert updated_task.id == original_task.id
        assert updated_task.title == "Original title"
        assert updated_task.description == "Updated description"
        assert updated_task.completed is False

    def test_task_update_method_creates_new_task_with_both_updated(self):
        """Test that update() method returns a new task with both title and description updated."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Original title",
            description="Original description",
            completed=False
        )

        updated_task = original_task.update(
            title="Updated title",
            description="Updated description"
        )

        assert updated_task.id == original_task.id
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Updated description"
        assert updated_task.completed is False

    def test_task_update_method_with_empty_title_raises_error(self):
        """Test that update() method with empty title raises ValueError."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Original title",
            description="Original description",
            completed=False
        )

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            original_task.update(title="")

    def test_task_update_method_with_whitespace_only_title_raises_error(self):
        """Test that update() method with whitespace-only title raises ValueError."""
        task_id = TaskId(1)
        original_task = Task(
            id=task_id,
            title="Original title",
            description="Original description",
            completed=False
        )

        with pytest.raises(ValueError, match="Task title cannot be empty or whitespace-only"):
            original_task.update(title="   ")