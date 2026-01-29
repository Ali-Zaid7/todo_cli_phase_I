"""
Complete command for toggling task completion status.
"""
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import ToggleCompleteRequest
from src.presentation.console.console_io import ConsoleIO
from src.domain.exceptions.todo_exceptions import TaskNotFoundError


class CompleteCommand:
    """
    Command to handle task completion toggling.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the CompleteCommand.

        Args:
            service: The TodoService for task operations
            console_io: The ConsoleIO for input/output operations
        """
        self._service = service
        self._console_io = console_io

    def execute(self) -> None:
        """
        Execute the complete task command.
        """
        try:
            task_id = self._console_io.get_task_id()

            # Ask user if they want to mark as complete or incomplete
            status_input = self._console_io.get_input("Mark as complete (c) or incomplete (i)? [c/i]: ").strip().lower()
            if status_input in ['c', 'complete', '']:
                complete = True
                action = "complete"
            elif status_input in ['i', 'incomplete']:
                complete = False
                action = "incomplete"
            else:
                self._console_io.display_error("Invalid input. Use 'c' for complete or 'i' for incomplete.")
                return

            request = ToggleCompleteRequest(task_id=task_id, complete=complete)
            response = self._service.toggle_task_completion(request)

            status_text = "Complete" if response.completed else "Incomplete"
            self._console_io.display_output(f"Task {response.id} marked as {status_text}")

        except TaskNotFoundError as e:
            self._console_io.display_error(str(e))
        except Exception as e:
            self._console_io.display_error(f"Failed to toggle task completion: {str(e)}")