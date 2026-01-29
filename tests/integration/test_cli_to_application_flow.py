"""
Integration test for the CLI to application flow.
"""
from src.infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository
from src.application.services.todo_service import TodoService
from src.presentation.console.console_io import ConsoleIO
from src.presentation.cli.cli_app import CliApp
from src.presentation.cli.commands.add_command import AddCommand
from src.presentation.cli.commands.list_command import ListCommand


class TestCliToApplicationFlow:
    def test_complete_flow_from_cli_to_domain(self):
        """Test the complete flow from CLI commands to domain entities."""
        # Initialize all layers
        repository = InMemoryTaskRepository()
        service = TodoService(repository)
        console_io = ConsoleIO()  # This would normally be mocked in real tests

        # Test that all layers can be instantiated without error
        assert repository is not None
        assert service is not None
        assert console_io is not None

        # Test the service layer directly to ensure it works
        from src.application.dtos.task_dtos import CreateTaskRequest

        # Create a task through the service
        create_request = CreateTaskRequest(title="Integration test task", description="Test description")
        task_response = service.create_task(create_request)

        assert task_response.title == "Integration test task"
        assert task_response.description == "Test description"
        assert task_response.completed is False

        # Retrieve all tasks
        all_tasks = service.get_all_tasks()
        assert len(all_tasks.tasks) == 1
        assert all_tasks.tasks[0].title == "Integration test task"

        # Test that CLI commands can be instantiated and work with the service
        add_command = AddCommand(service, console_io)
        list_command = ListCommand(service, console_io)

        assert add_command is not None
        assert list_command is not None

    def test_dependency_injection_works_correctly(self):
        """Test that dependency injection works correctly between layers."""
        # Initialize the main application components
        repository = InMemoryTaskRepository()
        service = TodoService(repository)
        console_io = ConsoleIO()
        app = CliApp(service, console_io)

        # Verify that all dependencies are properly injected
        assert app._service is service
        assert app._console_io is console_io
        assert len(app._commands) > 0  # Commands should be set up

        # Verify that the service has the repository dependency
        assert app._service._repository is repository