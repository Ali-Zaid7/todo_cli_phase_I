"""
Console input/output abstraction for CLI interface.
"""
from typing import Optional
from src.application.dtos.task_dtos import TaskResponse, TaskListResponse


class ConsoleIO:
    """
    Handles console input and output operations for the CLI interface.
    """

    def get_input(self, prompt: str = "") -> str:
        """
        Read user input from the console.

        Args:
            prompt: Optional prompt to display before reading input

        Returns:
            The user's input as a string
        """
        return input(prompt)

    def display_output(self, message: str) -> None:
        """
        Display a message to the console.

        Args:
            message: The message to display
        """
        print(message)

    def display_error(self, message: str) -> None:
        """
        Display an error message to the console.

        Args:
            message: The error message to display
        """
        print(f"Error: {message}")

    def display_menu(self) -> None:
        """
        Display the main menu options to the console.
        """
        menu = """
Todo Application
================
1. Add Task
2. List Tasks
3. Update Task
4. Complete Task
5. Delete Task
6. Exit
"""
        self.display_output(menu)

    def display_task(self, task_response: TaskResponse) -> None:
        """
        Display a single task in a formatted way.

        Args:
            task_response: The task response to display
        """
        status = "Complete" if task_response.completed else "Incomplete"
        self.display_output(f"[{task_response.id}] {task_response.title}")

        if task_response.description:
            self.display_output(f"    {task_response.description}")

        self.display_output(f"    Status: {status}")
        self.display_output("")

    def display_tasks_list(self, task_list_response: TaskListResponse) -> None:
        """
        Display a list of tasks in a formatted way.

        Args:
            task_list_response: The task list response to display
        """
        if not task_list_response.tasks:
            self.display_output("No tasks found.")
            return

        self.display_output(f"\nTasks ({task_list_response.total_count} total, "
                           f"{task_list_response.completed_count} completed, "
                           f"{task_list_response.pending_count} pending):")
        self.display_output("-" * 50)

        for task in task_list_response.tasks:
            self.display_task(task)

    def get_task_details(self) -> tuple[str, Optional[str]]:
        """
        Get task details from user input.

        Returns:
            Tuple of (title, description) where description can be None
        """
        title = self.get_input("Title: ").strip()

        description_input = self.get_input("Description (optional): ").strip()
        description = description_input if description_input else None

        return title, description

    def get_task_id(self) -> int:
        """
        Get task ID from user input.

        Returns:
            The task ID as an integer
        """
        while True:
            try:
                task_id_input = self.get_input("Task ID: ").strip()
                task_id = int(task_id_input)
                if task_id <= 0:
                    self.display_error("Task ID must be a positive number")
                    continue
                return task_id
            except ValueError:
                self.display_error("Please enter a valid number for Task ID")

    def get_task_updates(self) -> tuple[Optional[str], Optional[str]]:
        """
        Get task update details from user input.

        Returns:
            Tuple of (new_title, new_description) where either can be None
        """
        title_input = self.get_input("New title (press Enter to skip): ").strip()
        new_title = title_input if title_input else None

        desc_input = self.get_input("New description (press Enter to skip): ").strip()
        new_description = desc_input if desc_input else None

        return new_title, new_description

    def confirm_action(self, action: str) -> bool:
        """
        Ask user to confirm an action.

        Args:
            action: The action to confirm

        Returns:
            True if user confirms, False otherwise
        """
        confirmation = self.get_input(f"Are you sure you want to {action}? (y/N): ").strip().lower()
        return confirmation in ['y', 'yes']