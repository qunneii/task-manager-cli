from models import Task

class Service:
    def __init__(self, ):
        self.taskList = []

    def add(self, name):
        task = Task(name)
        self.taskList.append(task)

    def list_all(self):
        return self.taskList

    def update_name(self):
        task_as_dict = self.task.to_dict()
        task_as_dict['name'] = input()

    def update_status(self):
        #тут реализую через if eilf смену статуса, скорее всего с чекбоксами
        pass

    def _find(self, task_id):
        for task in self.taskList:
            if task.id == task_id:
                return task

    def delete(self, task_id):
        task = self.taskList._find(task_id)
        self.taskList.remove(task)