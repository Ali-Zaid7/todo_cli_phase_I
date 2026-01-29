"""
Unit tests for the AddCommand class.
"""
from unittest.mock import Mock
from src.presentation.cli.commands.add_command import AddCommand
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import TaskResponse
from src.presentation.console.console_io import ConsoleIO


class TestAddCommand:
    def test_execute_successfully_creates_task(self):
        """Test that execute successfully creates a task."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return specific inputs
        mock_console_io.get_task_details.return_value = ("Test title", "Test description")

        # Mock the service to return a task response
        expected_response = TaskResponse(
            id=1,
            title="Test title",
            description="Test description",
            completed=False,
            created_at=None
        )
        mock_service.create_task.return_value = expected_response

        command = AddCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_details.assert_called_once()
        mock_service.create_task.assert_called_once()
        mock_console_io.display_output.assert_called_with(
            "Task 'Test title' created successfully with ID 1"
        )

    def test_execute_handles_empty_title_error(self):
        """Test that execute handles empty title error."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return empty title
        mock_console_io.get_task_details.return_value = ("", "Test description")

        command = AddCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_details.assert_called_once()
        mock_service.create_task.assert_not_called()
        mock_console_io.display_error.assert_called_with("Task title cannot be empty")

    def test_execute_handles_service_exception(self):
        """Test that execute handles service exceptions."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return specific inputs
        mock_console_io.get_task_details.return_value = ("Test title", "Test description")

        # Mock the service to raise an exception
        mock_service.create_task.side_effect = Exception("Service error")

        command = AddCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_details.assert_called_once()
        mock_service.create_task.assert_called_once()
        mock_console_io.display_error.assert_called_with("Service error")