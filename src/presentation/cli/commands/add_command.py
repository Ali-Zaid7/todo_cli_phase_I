"""
Add command module to handle task creation.
"""
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import CreateTaskRequest
from src.presentation.console.console_io import ConsoleIO


class AddCommand:
    """
    Command class that handles task creation functionality.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the AddCommand with service and console I/O dependencies.

        Args:
            service: The TodoService to use for task operations
            console_io: The ConsoleIO to use for input/output
        """
        self._service = service
        self._console_io = console_io

    def execute(self) -> None:
        """
        Execute the add command to create a new task.
        """
        try:
            self._console_io.display_output("\n--- Add New Task ---")
            title, description = self._console_io.get_task_details()

            if not title:
                self._console_io.display_error("Task title cannot be empty")
                return

            request = CreateTaskRequest(title=title, description=description)
            response = self._service.create_task(request)

            self._console_io.display_output(f"Task '{response.title}' created successfully with ID {response.id}")
        except Exception as e:
            self._console_io.display_error(str(e))