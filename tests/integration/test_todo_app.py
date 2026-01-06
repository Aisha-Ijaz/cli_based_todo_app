"""
Integration tests for the Todo application.
Tests the interaction between different components.
"""

import io
import sys
from unittest.mock import patch
from src.todo_app.models.task import Task
from src.todo_app.services.task_service import TaskService
from src.todo_app.ui.console import ConsoleUI


class TestTodoAppIntegration:
    """Integration tests for the Todo application."""
    
    def setup_method(self):
        """Set up a fresh TaskService and ConsoleUI for each test."""
        self.service = TaskService()
        self.ui = ConsoleUI(self.service)
    
    def test_add_and_view_tasks(self):
        """Test adding tasks and then viewing them."""
        # Add some tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        task3 = self.service.add_task("Task 3")
        
        # Get all tasks
        tasks = self.service.get_all_tasks()
        
        # Verify all tasks are present
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[0].title == "Task 1"
        assert tasks[0].description == "Description 1"
        assert tasks[0].completed is False
        
        assert tasks[1].id == 2
        assert tasks[1].title == "Task 2"
        assert tasks[1].description == "Description 2"
        assert tasks[1].completed is False
        
        assert tasks[2].id == 3
        assert tasks[2].title == "Task 3"
        assert tasks[2].description == ""
        assert tasks[2].completed is False
    
    def test_update_task_flow(self):
        """Test the complete flow of adding, updating, and verifying a task."""
        # Add a task
        original_task = self.service.add_task("Original Title", "Original Description")
        assert original_task.title == "Original Title"
        assert original_task.description == "Original Description"
        
        # Update the task
        updated = self.service.update_task(original_task.id, "Updated Title", "Updated Description")
        assert updated is True
        
        # Verify the update
        updated_task = self.service.get_task_by_id(original_task.id)
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"
    
    def test_delete_task_flow(self):
        """Test the complete flow of adding, deleting, and verifying deletion of a task."""
        # Add a task
        task = self.service.add_task("Task to Delete", "Description")
        assert self.service.get_task_by_id(task.id) is not None
        
        # Delete the task
        deleted = self.service.delete_task(task.id)
        assert deleted is True
        
        # Verify the deletion
        assert self.service.get_task_by_id(task.id) is None
    
    def test_toggle_task_status_flow(self):
        """Test the complete flow of adding, toggling status, and verifying."""
        # Add a task (default status is incomplete)
        task = self.service.add_task("Task to Toggle", "Description")
        assert task.completed is False
        
        # Toggle the status
        toggled = self.service.toggle_task_status(task.id)
        assert toggled is True
        
        # Verify the status changed
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is True
        
        # Toggle back to incomplete
        toggled = self.service.toggle_task_status(task.id)
        assert toggled is True
        
        # Verify the status changed back
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is False
    
    def test_complete_workflow(self):
        """Test a complete workflow: add, view, update, toggle, delete."""
        # Add multiple tasks
        task1 = self.service.add_task("First Task", "Description for first task")
        task2 = self.service.add_task("Second Task", "Description for second task")
        
        # Verify they were added
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 2
        
        # Update one task
        self.service.update_task(task1.id, "Updated First Task")
        updated_task = self.service.get_task_by_id(task1.id)
        assert updated_task.title == "Updated First Task"
        
        # Toggle status of the other task
        self.service.toggle_task_status(task2.id)
        toggled_task = self.service.get_task_by_id(task2.id)
        assert toggled_task.completed is True
        
        # Delete one task
        self.service.delete_task(task1.id)
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 2