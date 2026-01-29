"""
Contract tests for the TaskRepository protocol.
"""
from abc import ABC
from typing import List, Optional
from src.domain.entities.task import Task
from src.domain.entities.task_id import TaskId
from src.application.protocols.repository_protocol import TaskRepository


class MockTaskRepository(TaskRepository):
    """Mock implementation of TaskRepository for testing."""

    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def save(self, task: Task) -> Task:
        self._tasks[task.id] = task
        return task

    def find_by_id(self, task_id: TaskId) -> Optional[Task]:
        return self._tasks.get(task_id)

    def find_all(self) -> List[Task]:
        return list(self._tasks.values())

    def delete(self, task_id: TaskId) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def next_id(self) -> TaskId:
        next_id = TaskId(self._next_id)
        self._next_id += 1
        return next_id


def test_repository_protocol_implementation():
    """Test that a concrete implementation follows the TaskRepository protocol."""
    repo = MockTaskRepository()

    # Verify that the repository implements all required methods
    assert hasattr(repo, 'save')
    assert hasattr(repo, 'find_by_id')
    assert hasattr(repo, 'find_all')
    assert hasattr(repo, 'delete')
    assert hasattr(repo, 'next_id')

    # Verify method signatures by calling them
    from src.domain.entities.task import Task

    task_id = repo.next_id()
    task = Task(id=task_id, title="Test task")

    # Test save
    saved_task = repo.save(task)
    assert saved_task.id == task.id

    # Test find_by_id
    found_task = repo.find_by_id(task.id)
    assert found_task is not None
    assert found_task.id == task.id

    # Test find_all
    all_tasks = repo.find_all()
    assert len(all_tasks) >= 1
    assert any(t.id == task.id for t in all_tasks)

    # Test delete
    delete_result = repo.delete(task.id)
    assert delete_result is True
    assert repo.find_by_id(task.id) is None

    # Test next_id generates new IDs
    id1 = repo.next_id()
    id2 = repo.next_id()
    assert id1 != id2