
# task_manager.py
import json
from models.user import User
from models.task import Task

class TaskManager:
    def __init__(self, storage_file="storage.json"):
        self.storage_file = storage_file
        self.users = {}
        self.load_data()

    def load_data(self):
        try:
            with open(self.storage_file, "r") as f:
                data = json.load(f)
                for username, user_data in data.items():
                    self.users[username] = User.from_dict(user_data)
        except (FileNotFoundError, json.JSONDecodeError):
            self.users = {}

    def save_data(self):
        data = {username: user.to_dict() for username, user in self.users.items()}
        with open(self.storage_file, "w") as f:
            json.dump(data, f, indent=4)

    def register_user(self, username):
        if username not in self.users:
            self.users[username] = User(username)
            self.save_data()
        return self.users[username]

    def get_user(self, username):
        return self.users.get(username)

    def add_task(self, username, title, description, deadline, priority):
        user = self.get_user(username)
        if user:
            task = Task(title, description, deadline, priority)
            user.add_task(task)
            self.save_data()
            return task
        return None
