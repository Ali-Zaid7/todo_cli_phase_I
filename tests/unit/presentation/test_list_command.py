"""
Unit tests for the ListCommand class.
"""
from unittest.mock import Mock
from src.presentation.cli.commands.list_command import ListCommand
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import TaskResponse, TaskListResponse
from src.presentation.console.console_io import ConsoleIO


class TestListCommand:
    def test_execute_successfully_lists_tasks(self):
        """Test that execute successfully lists tasks."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the service to return a list response
        task_response = TaskResponse(
            id=1,
            title="Test task",
            description="Test description",
            completed=False,
            created_at=None
        )
        expected_response = TaskListResponse(tasks=[task_response])
        mock_service.get_all_tasks.return_value = expected_response

        command = ListCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_service.get_all_tasks.assert_called_once()
        mock_console_io.display_tasks_list.assert_called_once_with(expected_response)

    def test_execute_handles_service_exception(self):
        """Test that execute handles service exceptions."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the service to raise an exception
        mock_service.get_all_tasks.side_effect = Exception("Service error")

        command = ListCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_service.get_all_tasks.assert_called_once()
        mock_console_io.display_error.assert_called_with("Service error")