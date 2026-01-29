"""
List command module to handle task listing.
"""
from src.application.services.todo_service import TodoService
from src.presentation.console.console_io import ConsoleIO


class ListCommand:
    """
    Command class that handles task listing functionality.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the ListCommand with service and console I/O dependencies.

        Args:
            service: The TodoService to use for task operations
            console_io: The ConsoleIO to use for input/output
        """
        self._service = service
        self._console_io = console_io

    def execute(self) -> None:
        """
        Execute the list command to display all tasks.
        """
        try:
            self._console_io.display_output("\n--- All Tasks ---")
            response = self._service.get_all_tasks()
            self._console_io.display_tasks_list(response)
        except Exception as e:
            self._console_io.display_error(str(e))