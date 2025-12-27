#!/usr/bin/env python3
"""
Todo Console Application

A simple in-memory todo application that allows users to:
- Add tasks with title and description
- View all tasks with their completion status
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID

All data is stored in memory only and will be lost when the application exits.
"""

import sys
from typing import List, Optional


class Task:
    """
    Represents a single todo task with id, title, description, and completion status.
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Detailed description of the task (optional)
            completed (bool): Completion status of the task (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed


class TodoApp:
    """
    Todo application class that manages all tasks and provides user interface.
    """

    def __init__(self):
        """
        Initialize the TodoApp with empty task list and next ID counter.
        """
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> bool:
        """
        Add a new task to the todo list.

        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)

        Returns:
            bool: True if task was added successfully, False otherwise
        """
        if not title or not title.strip():
            print("Error: Task title cannot be empty.")
            return False

        task = Task(self.next_id, title.strip(), description.strip())
        self.tasks.append(task)
        print(f"Task added successfully with ID: {self.next_id}")
        self.next_id += 1
        return True

    def view_tasks(self) -> None:
        """
        Display all tasks with their ID, title, and completion status.
        """
        if not self.tasks:
            print("\nNo tasks found.")
            return

        print("\n--- Task List ---")
        for task in self.tasks:
            status = "✓" if task.completed else "○"
            print(f"ID: {task.id} | {status} | Title: {task.title}")
            if task.description:
                print(f"       Description: {task.description}")
        print("-----------------\n")

    def update_task(self, task_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool:
        """
        Update the title and/or description of an existing task.

        Args:
            task_id (int): ID of the task to update
            new_title (str, optional): New title for the task
            new_description (str, optional): New description for the task

        Returns:
            bool: True if task was updated successfully, False otherwise
        """
        task = self._find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        # Update title if provided
        if new_title is not None:
            if not new_title or not new_title.strip():
                print("Error: Task title cannot be empty.")
                return False
            task.title = new_title.strip()

        # Update description if provided
        if new_description is not None:
            task.description = new_description.strip()

        print(f"Task with ID {task_id} updated successfully.")
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted successfully, False otherwise
        """
        task = self._find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        self.tasks.remove(task)
        print(f"Task with ID {task_id} deleted successfully.")
        return True

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to toggle

        Returns:
            bool: True if task status was toggled successfully, False otherwise
        """
        task = self._find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        task.completed = not task.completed
        status = "completed" if task.completed else "incomplete"
        print(f"Task with ID {task_id} marked as {status}.")
        return True

    def _find_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id (int): ID of the task to find

        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def display_menu(self) -> None:
        """
        Display the main menu options to the user.
        """
        print("\n=== Todo Console Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("===============================")

    def get_user_choice(self) -> str:
        """
        Get user's menu choice.

        Returns:
            str: User's choice as a string
        """
        try:
            choice = input("Choose an option (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nApplication interrupted. Exiting...")
            sys.exit(0)

    def handle_add_task(self) -> None:
        """
        Handle the Add Task menu option.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()
        description = input("Enter task description (optional): ").strip()

        self.add_task(title, description)

    def handle_update_task(self) -> None:
        """
        Handle the Update Task menu option.
        """
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Get current task to show current values
        task = self._find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} does not exist.")
            return

        print(f"Current title: {task.title}")
        new_title = input("Enter new title (or press Enter to keep current): ").strip()
        if not new_title:  # If empty, keep current title
            new_title = task.title

        print(f"Current description: {task.description}")
        new_description = input("Enter new description (or press Enter to keep current): ").strip()
        if not new_description:  # If empty, keep current description
            new_description = task.description

        self.update_task(task_id, new_title, new_description)

    def handle_delete_task(self) -> None:
        """
        Handle the Delete Task menu option.
        """
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            self.delete_task(task_id)
        else:
            print("Delete operation cancelled.")

    def handle_toggle_task(self) -> None:
        """
        Handle the Mark Task Complete/Incomplete menu option.
        """
        print("\n--- Toggle Task Status ---")
        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        self.toggle_task_completion(task_id)

    def run(self) -> None:
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Console Application!")
        print("Type '6' or 'Exit' to quit the application.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.handle_add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.handle_update_task()
            elif choice == '4':
                self.handle_delete_task()
            elif choice == '5':
                self.handle_toggle_task()
            elif choice == '6':
                print("\nThank you for using the Todo Console Application. Goodbye!")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 6.")


def main():
    """
    Main function to run the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()