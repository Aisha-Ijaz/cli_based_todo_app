"""
Task service for the console-based Todo application.
Handles all business logic for task management using in-memory storage.
"""

from typing import Dict, List, Optional
from src.todo_app.models.task import Task


class TaskService:
    """
    Service class for managing tasks with in-memory storage.
    """

    def __init__(self):
        """Initialize the task service with an empty storage and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: Required title of the task
            description: Optional description of the task

        Returns:
            The newly created Task object

        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else "",
            completed=False
        )

        self._tasks[self._next_id] = task
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks sorted by ID.

        Returns:
            List of all Task objects sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was updated, False if the task was not found
        """
        task = self._tasks.get(task_id)
        if not task:
            return False

        # Update title if provided
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Task title cannot be empty")
            task.title = title

        # Update description if provided
        if description is not None:
            task.description = description.strip() if description else ""

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if the task was not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if the task was not found
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False