from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)
tasks = []

def add_task(title, description, due_date):

    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

    except ValueError as error:
        print(error)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)

    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number.")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = []

    for task in tasks:
        if not task["completed"]:
            pending_tasks.append(task)

    if pending_tasks:
        print("Pending Tasks:")

        for task in pending_tasks:
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Due Date: {task['due_date']}")
            print("--------------------")

    else:
        print("No pending tasks.")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total_tasks = len(tasks)

    if total_tasks == 0:
        return 0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    progress = (completed_tasks / total_tasks) * 100

    return progress
          