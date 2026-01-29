"""
Unit tests for the TaskId value object.
"""
import pytest
from src.domain.entities.task_id import TaskId


class TestTaskId:
    def test_task_id_creation_with_positive_value(self):
        """Test creating a TaskId with a positive value."""
        task_id = TaskId(1)

        assert task_id.value == 1
        assert int(task_id) == 1

    def test_task_id_creation_with_zero_raises_error(self):
        """Test that creating a TaskId with zero raises ValueError."""
        with pytest.raises(ValueError, match="TaskId must be positive"):
            TaskId(0)

    def test_task_id_creation_with_negative_value_raises_error(self):
        """Test that creating a TaskId with negative value raises ValueError."""
        with pytest.raises(ValueError, match="TaskId must be positive"):
            TaskId(-1)

    def test_task_id_equality(self):
        """Test that TaskIds with the same value are equal."""
        task_id1 = TaskId(1)
        task_id2 = TaskId(1)

        assert task_id1 == task_id2
        assert hash(task_id1) == hash(task_id2)

    def test_task_id_inequality(self):
        """Test that TaskIds with different values are not equal."""
        task_id1 = TaskId(1)
        task_id2 = TaskId(2)

        assert task_id1 != task_id2
        assert hash(task_id1) != hash(task_id2)