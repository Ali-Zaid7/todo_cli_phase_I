"""
Update command module to handle task updates.
"""
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import UpdateTaskRequest
from src.presentation.console.console_io import ConsoleIO


class UpdateCommand:
    """
    Command class that handles task update functionality.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the UpdateCommand with service and console I/O dependencies.

        Args:
            service: The TodoService to use for task operations
            console_io: The ConsoleIO to use for input/output
        """
        self._service = service
        self._console_io = console_io

    def execute(self) -> None:
        """
        Execute the update command to update an existing task.
        """
        try:
            self._console_io.display_output("\n--- Update Task ---")

            # Get task ID from user
            task_id = self._console_io.get_task_id()

            # Get update details from user
            new_title, new_description = self._console_io.get_task_updates()

            # Check if any updates were provided
            if new_title is None and new_description is None:
                self._console_io.display_error("No updates provided. Nothing to update.")
                return

            # Create update request
            request = UpdateTaskRequest(
                task_id=task_id,
                title=new_title,
                description=new_description
            )

            # Update the task
            response = self._service.update_task(request)

            self._console_io.display_output(f"Task ID {response.id} updated successfully")
            self._console_io.display_task(response)

        except Exception as e:
            self._console_io.display_error(str(e))