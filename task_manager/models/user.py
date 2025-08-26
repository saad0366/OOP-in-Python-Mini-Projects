

# models/user.py
from models.task import Task

class User:
    def __init__(self, username):
        self.username = username
        self.tasks = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def delete_task_by_id(self, task_id):
        for i, task in enumerate(self.tasks):
            if task.task_id == task_id:
                self.tasks.pop(i)
                return True
        return False

    def get_task_by_id(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def to_dict(self):
        return {
            "username": self.username,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        user = User(data["username"])
        user.tasks = [Task.from_dict(task) for task in data["tasks"]]
        return user
