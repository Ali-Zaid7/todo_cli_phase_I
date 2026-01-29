"""
Main CLI application controller with menu system.
"""
from typing import Dict
from src.application.services.todo_service import TodoService
from src.presentation.console.console_io import ConsoleIO
from src.presentation.cli.commands.add_command import AddCommand
from src.presentation.cli.commands.list_command import ListCommand
from src.presentation.cli.commands.update_command import UpdateCommand
from src.presentation.cli.commands.complete_command import CompleteCommand
from src.presentation.cli.commands.delete_command import DeleteCommand


class CliApp:
    """
    Main CLI application controller that manages the application flow.
    """

    def __init__(self, service: TodoService, console_io: ConsoleIO) -> None:
        """
        Initialize the CLI application with dependencies.

        Args:
            service: The TodoService for task operations
            console_io: The ConsoleIO for input/output operations
        """
        self._service = service
        self._console_io = console_io
        self._setup_commands()

    def _setup_commands(self) -> None:
        """Set up command handlers for the CLI."""
        self._commands: Dict[str, callable] = {}

        # Initialize command handlers
        add_command = AddCommand(self._service, self._console_io)
        list_command = ListCommand(self._service, self._console_io)
        update_command = UpdateCommand(self._service, self._console_io)
        complete_command = CompleteCommand(self._service, self._console_io)
        delete_command = DeleteCommand(self._service, self._console_io)

        self._commands['1'] = add_command.execute
        self._commands['2'] = list_command.execute
        self._commands['3'] = update_command.execute
        self._commands['4'] = complete_command.execute
        self._commands['5'] = delete_command.execute
        self._commands['add'] = add_command.execute
        self._commands['list'] = list_command.execute
        self._commands['update'] = update_command.execute
        self._commands['complete'] = complete_command.execute
        self._commands['delete'] = delete_command.execute

    def run(self) -> None:
        """
        Run the main CLI application loop.
        """
        self._console_io.display_output("Welcome to the Todo Application!")

        while True:
            try:
                self._console_io.display_menu()

                choice = self._console_io.get_input("Enter your choice (1-6): ").strip().lower()

                if choice in ['6', 'exit', 'quit']:
                    self._console_io.display_output("Thank you for using the Todo Application!")
                    break
                elif choice in self._commands:
                    self._commands[choice]()

                    # Pause to let user see the result
                    self._console_io.get_input("\nPress Enter to continue...")
                else:
                    self._console_io.display_error(f"Invalid choice: {choice}")
                    self._console_io.display_output("Please select a valid option (1-6)")

            except KeyboardInterrupt:
                self._console_io.display_output("\n\nExiting application...")
                break
            except Exception as e:
                self._console_io.display_error(f"An unexpected error occurred: {str(e)}")