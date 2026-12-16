from models import Task, Status

class TaskNotFoundError(Exception):
    def __init__(self, message: str = "Task was not found"):
        self.message = message

        super().__init__(self.message)

class Service:
    def __init__(self, storage):
        self.storage = storage
        self.taskList = storage.load()

    def add(self, name):
        task = Task(self._validate_name(name))
        self.taskList.append(task)
        self.storage.save(self.taskList)

    def list_all(self):
        return self.taskList

    def update_name(self, task_id, new_name: str):
        new_name = self._validate_name(new_name)
        task = self._find(task_id)
        task.name = new_name
        self.storage.save(self.taskList)

    def update_status(self, task_id, new_status: Status):
        if not isinstance(new_status, Status):
            raise ValueError(f"Invalid status: {new_status}")
        task = self._find(task_id)
        task.status = new_status
        self.storage.save(self.taskList)

    def _validate_name(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Task name cannot be empty")
        return name.strip()

    def _find(self, task_id):
        for task in self.taskList:
            if task.id == task_id:
                return task
        raise TaskNotFoundError()

    def delete(self, task_id):
        task = self._find(task_id)
        self.taskList.remove(task)
        self.storage.save(self.taskList)