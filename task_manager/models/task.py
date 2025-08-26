

# models/task.py
import uuid

class Task:
    def __init__(self, title, description, deadline, priority, task_id=None):
        self.task_id = task_id or str(uuid.uuid4())  # Unique ID
        self.title = title
        self.description = description
        self.deadline = deadline  # YYYY-MM-DD
        self.priority = priority  # Low, Medium, High
        self.status = "Pending"

    def mark_done(self):
        self.status = "Done"

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline,
            "priority": self.priority,
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        task = Task(
            data["title"],
            data["description"],
            data["deadline"],
            data["priority"],
            task_id=data.get("task_id")
        )
        task.status = data["status"]
        return task
