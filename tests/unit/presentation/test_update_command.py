"""
Unit tests for the UpdateCommand class.
"""
from unittest.mock import Mock
from src.presentation.cli.commands.update_command import UpdateCommand
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import TaskResponse
from src.presentation.console.console_io import ConsoleIO


class TestUpdateCommand:
    def test_execute_successfully_updates_task(self):
        """Test that execute successfully updates a task."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return specific inputs
        mock_console_io.get_task_id.return_value = 1
        mock_console_io.get_task_updates.return_value = ("New title", "New description")

        # Mock the service to return an updated task response
        expected_response = TaskResponse(
            id=1,
            title="New title",
            description="New description",
            completed=False,
            created_at=None
        )
        mock_service.update_task.return_value = expected_response

        command = UpdateCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_id.assert_called_once()
        mock_console_io.get_task_updates.assert_called_once()
        mock_service.update_task.assert_called_once()
        mock_console_io.display_output.assert_any_call(f"Task ID {expected_response.id} updated successfully")

    def test_execute_handles_no_updates_provided(self):
        """Test that execute handles case where no updates are provided."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return specific inputs (no updates)
        mock_console_io.get_task_id.return_value = 1
        mock_console_io.get_task_updates.return_value = (None, None)

        command = UpdateCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_id.assert_called_once()
        mock_console_io.get_task_updates.assert_called_once()
        mock_service.update_task.assert_not_called()
        mock_console_io.display_error.assert_called_with("No updates provided. Nothing to update.")

    def test_execute_handles_service_exception(self):
        """Test that execute handles service exceptions."""
        # Arrange
        mock_service = Mock(spec=TodoService)
        mock_console_io = Mock(spec=ConsoleIO)

        # Mock the console IO to return specific inputs
        mock_console_io.get_task_id.return_value = 1
        mock_console_io.get_task_updates.return_value = ("New title", "New description")

        # Mock the service to raise an exception
        mock_service.update_task.side_effect = Exception("Service error")

        command = UpdateCommand(mock_service, mock_console_io)

        # Act
        command.execute()

        # Assert
        mock_console_io.get_task_id.assert_called_once()
        mock_console_io.get_task_updates.assert_called_once()
        mock_service.update_task.assert_called_once()
        mock_console_io.display_error.assert_called_with("Service error")