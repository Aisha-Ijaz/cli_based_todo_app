"""
Unit tests for the Task model and TaskService.
"""

import pytest
from src.todo_app.models.task import Task
from src.todo_app.services.task_service import TaskService


class TestTask:
    """Tests for the Task model."""
    
    def test_task_creation(self):
        """Test creating a task with valid data."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
    
    def test_task_creation_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
    
    def test_task_title_validation(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError):
            Task(id=1, title="", description="Test Description")
        
        with pytest.raises(ValueError):
            Task(id=1, title="   ", description="Test Description")  # Only whitespace


class TestTaskService:
    """Tests for the TaskService."""
    
    def setup_method(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
    
    def test_add_task(self):
        """Test adding a task."""
        task = self.service.add_task("Test Task", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        
        # Verify the task is stored
        stored_task = self.service.get_task_by_id(1)
        assert stored_task is not None
        assert stored_task.id == 1
        assert stored_task.title == "Test Task"
    
    def test_add_task_without_description(self):
        """Test adding a task without description."""
        task = self.service.add_task("Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
    
    def test_add_task_auto_increment_id(self):
        """Test that task IDs are auto-incremented."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
    
    def test_get_all_tasks(self):
        """Test getting all tasks."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        self.service.add_task("Task 3")
        
        tasks = self.service.get_all_tasks()
        
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3
    
    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        added_task = self.service.add_task("Test Task", "Test Description")
        
        retrieved_task = self.service.get_task_by_id(added_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description
        assert retrieved_task.completed == added_task.completed
    
    def test_get_task_by_id_not_found(self):
        """Test getting a task that doesn't exist."""
        task = self.service.get_task_by_id(999)
        
        assert task is None
    
    def test_update_task_title(self):
        """Test updating a task's title."""
        task = self.service.add_task("Original Title", "Original Description")
        
        updated = self.service.update_task(task.id, "New Title")
        
        assert updated is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
    
    def test_update_task_description(self):
        """Test updating a task's description."""
        task = self.service.add_task("Original Title", "Original Description")
        
        updated = self.service.update_task(task.id, description="New Description")
        
        assert updated is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"
    
    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task = self.service.add_task("Original Title", "Original Description")
        
        updated = self.service.update_task(task.id, "New Title", "New Description")
        
        assert updated is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
    
    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        updated = self.service.update_task(999, "New Title")
        
        assert updated is False
    
    def test_update_task_empty_title(self):
        """Test that updating a task with empty title raises ValueError."""
        task = self.service.add_task("Original Title")
        
        with pytest.raises(ValueError):
            self.service.update_task(task.id, "")
    
    def test_delete_task(self):
        """Test deleting a task."""
        task = self.service.add_task("Test Task")
        
        deleted = self.service.delete_task(task.id)
        
        assert deleted is True
        assert self.service.get_task_by_id(task.id) is None
    
    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        deleted = self.service.delete_task(999)
        
        assert deleted is False
    
    def test_toggle_task_status(self):
        """Test toggling a task's completion status."""
        task = self.service.add_task("Test Task")
        assert task.completed is False  # Default status
        
        # Toggle to complete
        toggled = self.service.toggle_task_status(task.id)
        assert toggled is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is True
        
        # Toggle back to incomplete
        toggled = self.service.toggle_task_status(task.id)
        assert toggled is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is False
    
    def test_toggle_task_status_not_found(self):
        """Test toggling status of a task that doesn't exist."""
        toggled = self.service.toggle_task_status(999)
        
        assert toggled is False