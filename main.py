from storage import Storage
from service import Service
from models import Status


def main():
    storage = Storage("tasksFile.json")
    service = Service(storage)

    def print_tasks(tasks):
        for index, task in enumerate(tasks, start = 1):
            print(f'{index}: {task.name} status: {task.status.value}')

    def find_task_id(tasks, num):
        for task in tasks:
            task = tasks[num - 1]
            return task.id

    while True:
        print('''\nenter:
        1 to add a task
        2 to list all the tasks
        3 to update name of a task
        4 to update status
        5 to delete a task
        0 to exit from the menu
        ''')
        menu = int(input())
        match menu:
            case 1:
                print('enter a task:')
                service.add(name = input())
                print('task was successfully added!')
                
            case 2:
                print('list of your tasks:')
                print_tasks(service.list_all())

            case 3:
                print('enter new description for your task')
                service.update_name(task_id = find_task_id(service.list_all(), int(input())), new_name = input())
                print('task description was successfully changed!')
                
            case 4:
                print()
                service.update_status(task_id = find_task_id(service.list_all(), int(input())), new_status = Status(input()))
                print('task status was successfully changed!')

            case 5:
                service.delete(task_id = find_task_id(service.list_all(), int(input())))
                print('task was successfully deleted!')
            case 0:
                break
            case _:
                print('no such option. please, enter a number from the menu')
                

if __name__ == "__main__":
    main()