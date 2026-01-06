"""
Console UI for the Todo application.
Handles all user interactions through the console interface.
"""

from typing import Optional
from src.todo_app.services.task_service import TaskService


class ConsoleUI:
    """
    Console-based user interface for the Todo application.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the console UI with a task service.

        Args:
            task_service: The service to handle task operations
        """
        self.task_service = task_service
    
    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("         TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Complete/Incomplete")
        print("6. Exit")
        print("="*40)
    
    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.
        
        Returns:
            The user's choice as a string
        """
        return input("Enter your choice (1-6): ").strip()
    
    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        
        try:
            title = input("Enter task title (required): ").strip()
            if not title:
                print("Error: Task title cannot be empty.")
                return
            
            description = input("Enter task description (optional, press Enter to skip): ").strip()
            
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    
    def view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"{'ID':<4} {'Status':<10} {'Title':<20} {'Description'}")
        print("-" * 60)
        
        for task in tasks:
            status = "Complete" if task.completed else "Pending"
            title = task.title[:17] + "..." if len(task.title) > 20 else task.title
            description = task.description[:25] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<4} {status:<10} {title:<20} {description}")
    
    def update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        print(f"Current task: {task.title}")
        if task.description:
            print(f"Description: {task.description}")
        
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
        
        # Use None to indicate no change, or the new value if provided
        title_to_update = new_title if new_title else None
        description_to_update = new_description if new_description else None
        
        try:
            if title_to_update is not None or description_to_update is not None:
                # If description is empty string, we want to update it to empty
                if new_description == "":
                    description_to_update = ""
                
                updated = self.task_service.update_task(
                    task_id, 
                    title_to_update, 
                    description_to_update if new_description != "" or description_to_update is not None else None
                )
                
                if updated:
                    print("Task updated successfully!")
                else:
                    print("Failed to update task.")
            else:
                print("No changes made to the task.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    
    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        print(f"Task to delete: {task.title}")
        if task.description:
            print(f"Description: {task.description}")
        
        confirm = input("Are you sure you want to delete this task? (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y']:
            deleted = self.task_service.delete_task(task_id)
            if deleted:
                print("Task deleted successfully!")
            else:
                print("Failed to delete task.")
        else:
            print("Task deletion cancelled.")
    
    def toggle_task_status(self):
        """Handle toggling a task's completion status."""
        print("\n--- Toggle Task Status ---")
        
        try:
            task_id_str = input("Enter task ID to toggle status: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return
        
        new_status = "Complete" if not task.completed else "Pending"
        print(f"Current status: {'Complete' if task.completed else 'Pending'}")
        print(f"Task: {task.title}")
        
        confirm = input(f"Toggle status to {new_status}? (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y']:
            toggled = self.task_service.toggle_task_status(task_id)
            if toggled:
                print(f"Task status updated to: {'Complete' if task.completed else 'Pending'}")
            else:
                print("Failed to toggle task status.")
        else:
            print("Status toggle cancelled.")
    
    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task_status()
            elif choice == '6':
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")