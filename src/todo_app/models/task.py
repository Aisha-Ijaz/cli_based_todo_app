"""
Task model for the console-based Todo application.
Represents a single todo item with id, title, description, and completion status.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo task.
    
    Attributes:
        id: Unique identifier for the task (integer)
        title: Required title of the task (string)
        description: Optional description of the task (string)
        completed: Boolean indicating if the task is completed (default: False)
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")