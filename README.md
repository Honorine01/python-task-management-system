# Task Management System

## Project Description

The Task Management System is a Python application that allows users to organize and track their tasks through a simple command-line interface.

Users can add tasks, mark tasks as complete, view pending tasks, and monitor their task completion progress.

## Features

- Add new tasks with a title, description, and due date.
- Validate task titles and descriptions to prevent empty inputs.
- Validate due dates using the YYYY-MM-DD format.
- Mark tasks as complete.
- View pending tasks.
- Calculate task completion progress as a percentage.
- Organize related functions into Python modules and a package.

## Project Structure

```text
python-task-management-system/
│
├── main.py
├── README.md
│
└── task_manager/
    ├── __init__.py
    ├── task_utils.py
    └── validation.py
```

## Technologies Used

- Python
- Git
- GitHub

## How to Run the Application

1. Clone the repository.
2. Navigate into the project directory.
3. Run the application using:

```bash
python main.py
```

## Menu Options

1. Add Task
2. Mark Task as Complete
3. View Pending Tasks
4. View Progress
5. Exit

## Data Storage

Tasks are stored in an in-memory Python list while the application is running. Task information is not permanently saved after the program exits.

## Author

Honorine Kosgei