"""
Main entry point for the Todo CLI application.
"""
from src.infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository
from src.application.services.todo_service import TodoService
from src.presentation.console.console_io import ConsoleIO
from src.presentation.cli.cli_app import CliApp


def main() -> None:
    """
    Main entry point for the Todo CLI application.
    Sets up all dependencies and runs the application.
    """
    # Initialize repository
    repository = InMemoryTaskRepository()

    # Initialize service with repository dependency
    service = TodoService(repository)

    # Initialize console I/O
    console_io = ConsoleIO()

    # Initialize and run the CLI application
    app = CliApp(service, console_io)
    app.run()


if __name__ == "__main__":
    main()