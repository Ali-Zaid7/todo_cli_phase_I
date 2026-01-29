"""
Unit tests for the ConsoleIO class.
"""
import io
import sys
from unittest.mock import patch, MagicMock
from src.presentation.console.console_io import ConsoleIO
from src.application.dtos.task_dtos import TaskResponse, TaskListResponse


class TestConsoleIO:
    def test_get_input_calls_input_function(self):
        """Test that get_input calls the input function with the prompt."""
        console_io = ConsoleIO()

        with patch('builtins.input', return_value='test input'):
            result = console_io.get_input("Enter something: ")

        assert result == 'test input'

    def test_display_output_prints_message(self):
        """Test that display_output prints the message."""
        console_io = ConsoleIO()

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_output("Test message")

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue().strip()
        assert output == "Test message"

    def test_display_error_prints_error_message(self):
        """Test that display_error prints an error message with prefix."""
        console_io = ConsoleIO()

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_error("Something went wrong")

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue().strip()
        assert output == "Error: Something went wrong"

    def test_display_menu_prints_menu(self):
        """Test that display_menu prints the menu."""
        console_io = ConsoleIO()

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_menu()

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "Todo Application" in output
        assert "1. Add Task" in output
        assert "2. List Tasks" in output
        assert "6. Exit" in output

    def test_display_task_formats_single_task(self):
        """Test that display_task formats a single task correctly."""
        console_io = ConsoleIO()
        task = TaskResponse(
            id=1,
            title="Test task",
            description="Test description",
            completed=False,
            created_at=None
        )

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_task(task)

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "[1] Test task" in output
        assert "Test description" in output
        assert "Status: Incomplete" in output

    def test_display_task_without_description(self):
        """Test that display_task handles tasks without description."""
        console_io = ConsoleIO()
        task = TaskResponse(
            id=1,
            title="Test task",
            description=None,
            completed=True,
            created_at=None
        )

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_task(task)

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "[1] Test task" in output
        assert "Status: Complete" in output
        # Should not have description line

    def test_display_tasks_list_with_tasks(self):
        """Test that display_tasks_list formats a list of tasks correctly."""
        console_io = ConsoleIO()
        task1 = TaskResponse(
            id=1,
            title="Task 1",
            description="Description 1",
            completed=False,
            created_at=None
        )
        task2 = TaskResponse(
            id=2,
            title="Task 2",
            description=None,
            completed=True,
            created_at=None
        )
        task_list = TaskListResponse(tasks=[task1, task2])

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_tasks_list(task_list)

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "Tasks (2 total, 1 completed, 1 pending)" in output
        assert "Task 1" in output
        assert "Task 2" in output
        assert "Description 1" in output

    def test_display_tasks_list_empty(self):
        """Test that display_tasks_list handles empty list."""
        console_io = ConsoleIO()
        task_list = TaskListResponse(tasks=[])

        # Capture printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output

        console_io.display_tasks_list(task_list)

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "No tasks found." in output

    def test_get_task_details_prompts_for_input(self):
        """Test that get_task_details prompts for title and description."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['Test title', 'Test description']):
            title, description = console_io.get_task_details()

        assert title == 'Test title'
        assert description == 'Test description'

    def test_get_task_details_optional_description(self):
        """Test that get_task_details handles optional description."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['Test title', '']):
            title, description = console_io.get_task_details()

        assert title == 'Test title'
        assert description is None

    def test_get_task_id_returns_integer(self):
        """Test that get_task_id returns an integer."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['123']):
            task_id = console_io.get_task_id()

        assert task_id == 123

    def test_get_task_id_rejects_invalid_input(self):
        """Test that get_task_id handles invalid input."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['abc', '456']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                task_id = console_io.get_task_id()

        assert task_id == 456
        assert "Please enter a valid number for Task ID" in mock_stdout.getvalue()

    def test_get_task_id_rejects_non_positive_numbers(self):
        """Test that get_task_id rejects non-positive numbers."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['0', '-5', '789']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                task_id = console_io.get_task_id()

        assert task_id == 789
        assert "Task ID must be a positive number" in mock_stdout.getvalue()

    def test_get_task_updates_prompts_for_updates(self):
        """Test that get_task_updates prompts for title and description updates."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['New title', 'New description']):
            new_title, new_description = console_io.get_task_updates()

        assert new_title == 'New title'
        assert new_description == 'New description'

    def test_get_task_updates_skips_fields(self):
        """Test that get_task_updates allows skipping fields."""
        console_io = ConsoleIO()

        with patch('builtins.input', side_effect=['', '']):
            new_title, new_description = console_io.get_task_updates()

        assert new_title is None
        assert new_description is None

    def test_confirm_action_confirms_yes(self):
        """Test that confirm_action returns True for 'y' or 'yes'."""
        console_io = ConsoleIO()

        with patch('builtins.input', return_value='y'):
            result = console_io.confirm_action("delete task")

        assert result is True

    def test_confirm_action_confirms_yes_full(self):
        """Test that confirm_action returns True for 'yes'."""
        console_io = ConsoleIO()

        with patch('builtins.input', return_value='yes'):
            result = console_io.confirm_action("delete task")

        assert result is True

    def test_confirm_action_denies_otherwise(self):
        """Test that confirm_action returns False for other inputs."""
        console_io = ConsoleIO()

        with patch('builtins.input', return_value='n'):
            result = console_io.confirm_action("delete task")

        assert result is False