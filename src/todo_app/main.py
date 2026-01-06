"""
Main entry point for the console-based Todo application.
"""

import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.todo_app.services.task_service import TaskService
from src.todo_app.ui.console import ConsoleUI


def main():
    """
    Main function to run the Todo application.
    Initializes the task service and console UI, then starts the application loop.
    """
    # Initialize the task service
    task_service = TaskService()

    # Initialize the console UI with the task service
    console_ui = ConsoleUI(task_service)

    # Run the application
    console_ui.run()


if __name__ == "__main__":
    # Initialize the task service
    task_service = TaskService()

    # Initialize the console UI with the task service
    console_ui = ConsoleUI(task_service)

    # Run the application
    console_ui.run()