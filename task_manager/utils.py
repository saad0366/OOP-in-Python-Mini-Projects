
import datetime

def validate_date(date_str):
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def validate_priority(priority):
    return priority.capitalize() in ["Low", "Medium", "High"]

def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return
    print("\n{:<36} {:<20} {:<10} {:<12} {:<10}".format("Task ID", "Title", "Priority", "Deadline", "Status"))
    print("-" * 90)
    for task in tasks:
        print("{:<36} {:<20} {:<10} {:<12} {:<10}".format(
            task.task_id, task.title, task.priority, task.deadline, task.status
        ))
