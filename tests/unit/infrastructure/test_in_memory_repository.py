"""
Unit tests for the InMemoryTaskRepository.
"""
import pytest
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


class TestInMemoryTaskRepository:
    def test_initial_state(self):
        """Test that the repository starts with empty storage."""
        repo = InMemoryTaskRepository()

        assert len(repo.find_all()) == 0

    def test_save_task(self):
        """Test saving a task to the repository."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)
        task = Task(id=task_id, title="Test task")

        saved_task = repo.save(task)

        assert saved_task.id == task.id
        assert saved_task.title == task.title
        assert len(repo.find_all()) == 1

    def test_find_by_id_existing_task(self):
        """Test finding an existing task by ID."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)
        task = Task(id=task_id, title="Test task")
        repo.save(task)

        found_task = repo.find_by_id(task_id)

        assert found_task is not None
        assert found_task.id == task.id
        assert found_task.title == task.title

    def test_find_by_id_non_existing_task(self):
        """Test finding a non-existing task by ID."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)

        found_task = repo.find_by_id(task_id)

        assert found_task is None

    def test_find_all_with_multiple_tasks(self):
        """Test finding all tasks."""
        repo = InMemoryTaskRepository()
        task1 = Task(id=TaskId(1), title="Task 1")
        task2 = Task(id=TaskId(2), title="Task 2")
        repo.save(task1)
        repo.save(task2)

        all_tasks = repo.find_all()

        assert len(all_tasks) == 2
        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids

    def test_find_all_empty_repository(self):
        """Test finding all tasks in an empty repository."""
        repo = InMemoryTaskRepository()

        all_tasks = repo.find_all()

        assert len(all_tasks) == 0

    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)
        task = Task(id=task_id, title="Test task")
        repo.save(task)

        result = repo.delete(task_id)

        assert result is True
        assert repo.find_by_id(task_id) is None
        assert len(repo.find_all()) == 0

    def test_delete_non_existing_task(self):
        """Test deleting a non-existing task."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)

        result = repo.delete(task_id)

        assert result is False

    def test_next_id_generates_sequential_ids(self):
        """Test that next_id generates sequential IDs."""
        repo = InMemoryTaskRepository()

        id1 = repo.next_id()
        id2 = repo.next_id()
        id3 = repo.next_id()

        assert id1.value == 1
        assert id2.value == 2
        assert id3.value == 3

    def test_save_overwrites_existing_task(self):
        """Test that saving a task with an existing ID overwrites the previous one."""
        repo = InMemoryTaskRepository()
        task_id = TaskId(1)
        original_task = Task(id=task_id, title="Original task")
        updated_task = Task(id=task_id, title="Updated task")

        repo.save(original_task)
        repo.save(updated_task)

        found_task = repo.find_by_id(task_id)
        assert found_task.title == "Updated task"