# Task Manager CLI

A command-line task management application built with Python. This project demonstrates core Python skills including file I/O, data structures, error handling, and object-oriented programming.

## Features

- Add, update, and delete tasks
- List tasks with filtering by status
- View task statistics and completion rates
- Persistent data storage using JSON
- Priority levels (low, medium, high)
- Task status tracking (pending, in_progress, completed)
- Timestamp tracking for task creation

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone or download this repository
2. Ensure Python 3.6+ is installed on your system
3. No additional packages required

## Usage

Run the application:

```bash
python task_manager.py
```

### Available Commands

- `add <title> [description] [priority]` - Add a new task
  - Example: `add "Complete project" "Finish the Python project" high`

- `list [status]` - List all tasks (optionally filter by status)
  - Example: `list pending` or `list completed`

- `update <id> <field> <value>` - Update a task
  - Example: `update 1 status completed`
  - Fields: `title`, `description`, `priority`, `status`

- `delete <id>` - Delete a task
  - Example: `delete 1`

- `stats` - Display task statistics

- `help` - Show help message

- `exit` - Exit the application

### Example Session

```
task-manager> add "Learn Python" "Complete Python basics" high
Task 'Learn Python' added successfully!

task-manager> add "Build project" "Create a portfolio project" medium
Task 'Build project' added successfully!

task-manager> list
======================================================================
ID    Title                      Priority   Status     Created
======================================================================
1     Learn Python               high       pending    2024-01-15 10:30:00
2     Build project              medium     pending    2024-01-15 10:31:00
======================================================================

task-manager> update 1 status completed
Task 1 updated successfully!

task-manager> stats
==================================================
Task Statistics
==================================================
Total Tasks:     2
Pending:         1
In Progress:     0
Completed:       1
Completion Rate: 50.0%
==================================================
```

## Project Structure

```
.
├── task_manager.py    # Main application (TaskManager class + CLI)
├── tasks.json         # Data storage (created automatically)
├── requirements.txt   # Dependencies (none required)
└── README.md          # This file
```

## Technical Highlights

- **Object-Oriented Design**: Clean class-based architecture
- **File Persistence**: JSON-based data storage
- **Error Handling**: Input validation and clear error messages
- **Type Hints**: Python type annotations for code clarity
- **Data Validation**: Input sanitization and validation

## Skills Demonstrated

- Python programming fundamentals
- Object-oriented programming (OOP)
- File I/O operations
- JSON data handling
- Command-line interface development
- Error handling and validation
- Code organization and structure

## Future Enhancements

- Add due dates and reminders
- Implement task categories/tags
- Add search functionality
- Export tasks to CSV/Excel
- Implement task dependencies

## License

This project is open source and available for educational purposes.
