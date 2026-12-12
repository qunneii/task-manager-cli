from models import Task

class Service:
    def __init__(self):
        self.task = Task('помыть полы')

    def add(self):
        self.taskList = []
        self.taskList.append(self.task)

    def list_all(self):
        print(self.taskList)

    def update(self):
        pass

    def delete(self):
        del self.task[Task.id]
        
    def mark_completed(self):
        self.task[Task.status == 'completed']