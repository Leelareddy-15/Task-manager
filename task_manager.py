"""
Task Manager CLI Application
A simple command-line task management system with file persistence.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TaskManager:
    """Manages tasks with CRUD operations and file persistence."""
    
    def __init__(self, data_file: str = "tasks.json"):
        """Initialize TaskManager with data file."""
        self.data_file = data_file
        self.tasks = self._load_tasks()
    
    def _load_tasks(self):
        """Load tasks from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []
    
    def _save_tasks(self):
        """Save tasks to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.tasks, f, indent=2)
            return True
        except IOError:
            print("Error: Could not save tasks to file.")
            return False
    
    def add_task(self, title: str, description: str = "", priority: str = "medium"):
        """Add a new task."""
        if not title.strip():
            print("Error: Task title cannot be empty.")
            return False
        
        if priority not in ["low", "medium", "high"]:
            priority = "medium"
        
        task = {
            "id": len(self.tasks) + 1,
            "title": title.strip(),
            "description": description.strip(),
            "priority": priority.lower(),
            "status": "pending",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.tasks.append(task)
        if self._save_tasks():
            print(f"✓ Task '{title}' added successfully!")
            return True
        return False
    
    def list_tasks(self, status_filter: Optional[str] = None):
        """Display all tasks or filtered by status."""
        if not self.tasks:
            print("No tasks found.")
            return
        
        filtered_tasks = self.tasks
        if status_filter:
            filtered_tasks = [t for t in self.tasks if t["status"] == status_filter]
        
        if not filtered_tasks:
            print(f"No tasks found with status '{status_filter}'.")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<5} {'Title':<25} {'Priority':<10} {'Status':<10} {'Created':<20}")
        print("="*70)
        
        for task in filtered_tasks:
            priority_symbol = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(task["priority"], "⚪")
            status_symbol = {"completed": "✓", "pending": "○", "in_progress": "◐"}.get(task["status"], "○")
            
            print(f"{task['id']:<5} {task['title'][:24]:<25} {priority_symbol} {task['priority']:<8} "
                  f"{status_symbol} {task['status']:<9} {task['created_at']:<20}")
        
        print("="*70 + "\n")
    
    def update_task(self, task_id: int, **kwargs):
        """Update task properties."""
        task = self._find_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        
        allowed_updates = ["title", "description", "priority", "status"]
        updated = False
        
        for key, value in kwargs.items():
            if key in allowed_updates:
                if key == "status" and value not in ["pending", "in_progress", "completed"]:
                    print(f"Error: Invalid status. Use: pending, in_progress, or completed.")
                    return False
                if key == "priority" and value not in ["low", "medium", "high"]:
                    print(f"Error: Invalid priority. Use: low, medium, or high.")
                    return False
                
                task[key] = value
                updated = True
        
        if updated and self._save_tasks():
            print(f"✓ Task {task_id} updated successfully!")
            return True
        return False
    
    def delete_task(self, task_id: int):
        """Delete a task by ID."""
        task = self._find_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        
        self.tasks.remove(task)
        # Reassign IDs
        for i, t in enumerate(self.tasks, 1):
            t["id"] = i
        
        if self._save_tasks():
            print(f"✓ Task {task_id} deleted successfully!")
            return True
        return False
    
    def _find_task(self, task_id: int):
        """Find a task by ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def get_statistics(self):
        """Display task statistics."""
        total = len(self.tasks)
        pending = sum(1 for t in self.tasks if t["status"] == "pending")
        in_progress = sum(1 for t in self.tasks if t["status"] == "in_progress")
        completed = sum(1 for t in self.tasks if t["status"] == "completed")
        
        print("\n" + "="*50)
        print("Task Statistics")
        print("="*50)
        print(f"Total Tasks:     {total}")
        print(f"Pending:        {pending}")
        print(f"In Progress:    {in_progress}")
        print(f"Completed:      {completed}")
        if total > 0:
            completion_rate = (completed / total) * 100
            print(f"Completion Rate: {completion_rate:.1f}%")
        print("="*50 + "\n")


def main():
    """Main CLI interface."""
    manager = TaskManager()
    
    print("="*70)
    print("Welcome to Task Manager CLI")
    print("="*70)
    print("\nCommands:")
    print("  add <title> [description] [priority]  - Add a new task")
    print("  list [status]                         - List all tasks (filter by status)")
    print("  update <id> <field> <value>           - Update a task")
    print("  delete <id>                           - Delete a task")
    print("  stats                                 - Show statistics")
    print("  help                                  - Show this help message")
    print("  exit                                  - Exit the application")
    print("\n" + "="*70 + "\n")
    
    while True:
        try:
            command = input("task-manager> ").strip().split()
            
            if not command:
                continue
            
            cmd = command[0].lower()
            
            if cmd == "exit":
                print("Goodbye!")
                break
            
            elif cmd == "help":
                print("\nCommands:")
                print("  add <title> [description] [priority]  - Add a new task")
                print("  list [status]                         - List all tasks")
                print("  update <id> <field> <value>            - Update a task")
                print("  delete <id>                           - Delete a task")
                print("  stats                                 - Show statistics")
                print("  exit                                  - Exit the application")
                print()
            
            elif cmd == "add":
                if len(command) < 2:
                    print("Error: Please provide a task title.")
                    continue
                
                title = command[1]
                last_word = command[-1].lower() if len(command) > 2 else ""
                priority = last_word if last_word in ["low", "medium", "high"] else "medium"
                description = " ".join(command[2:-1]) if len(command) > 3 else ""
                if len(command) == 3 and priority != "medium":
                    description = ""  # Only title and priority given
                elif description == last_word:
                    description = ""
                
                manager.add_task(title, description, priority)
            
            elif cmd == "list":
                status_filter = command[1] if len(command) > 1 else None
                manager.list_tasks(status_filter)
            
            elif cmd == "update":
                if len(command) < 4:
                    print("Error: Usage: update <id> <field> <value>")
                    print("Fields: title, description, priority, status")
                    continue
                
                try:
                    task_id = int(command[1])
                    field = command[2].lower()
                    value = " ".join(command[3:])
                    
                    if field in ["priority", "status"]:
                        value = value.lower()
                    
                    manager.update_task(task_id, **{field: value})
                except ValueError:
                    print("Error: Task ID must be a number.")
            
            elif cmd == "delete":
                if len(command) < 2:
                    print("Error: Please provide a task ID.")
                    continue
                
                try:
                    task_id = int(command[1])
                    manager.delete_task(task_id)
                except ValueError:
                    print("Error: Task ID must be a number.")
            
            elif cmd == "stats":
                manager.get_statistics()
            
            else:
                print(f"Unknown command: {cmd}. Type 'help' for available commands.")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
