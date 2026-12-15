from models import Task
import json

class Storage:
    def __init__(self, path):
        self.path = path

    def load(self):
        taskListTemporary = []
        try:
            with open(self.path, 'r') as f:
                tasks = json.load(f)
            for taskAsDict in tasks: #task - словарь из json
                taskListTemporary.append(Task.from_dict(taskAsDict))
            return taskListTemporary 
        except (FileNotFoundError, json.JSONDecodeError):
            return []


    def save(self, tasks):
        taskListTemporary = []
        for task in tasks:
            taskListTemporary.append(task.to_dict())
        with open(self.path, 'w') as f:
            json.dump(taskListTemporary, f)