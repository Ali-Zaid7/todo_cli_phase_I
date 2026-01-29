"""
Delete command for removing tasks.
"""
from src.application.services.todo_service import TodoService
from src.application.dtos.task_dtos import DeleteTaskRequest
from src.presentation.console.console_io import ConsoleIO
from src.domain.exceptions.todo_exceptions import TaskNotFoundError


class DeleteCommand:
    """
    Command to handle task deletion.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the DeleteCommand.

        Args:
            service: The TodoService for task operations
            console_io: The ConsoleIO for input/output operations
        """
        self._service = service
        self._console_io = console_io

    def execute(self) -> None:
        """
        Execute the delete task command.
        """
        try:
            task_id = self._console_io.get_task_id()

            # Confirm deletion
            if self._console_io.confirm_action(f"delete task {task_id}"):
                request = DeleteTaskRequest(task_id=task_id)
                self._service.delete_task(request)

                self._console_io.display_output(f"Task {task_id} deleted successfully")
            else:
                self._console_io.display_output("Deletion cancelled.")

        except TaskNotFoundError as e:
            self._console_io.display_error(str(e))
        except Exception as e:
            self._console_io.display_error(f"Failed to delete task: {str(e)}")