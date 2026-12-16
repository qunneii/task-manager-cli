from storage import Storage
from service import Service, TaskNotFoundError
from models import Status


def read_int(prompt, min_value, max_value):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f'"{raw}" is not a number. please, enter a number')
            continue
        if min_value <= value <= max_value:
            return value
        print(f'please, enter a number from {min_value} to {max_value}')


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('input cannot be empty. please, try again')


def print_tasks(tasks):
    for index, task in enumerate(tasks, start = 1):
        print(f'{index}: {task.name} status: {task.status.value}')


def choose_task_id(tasks):
    print_tasks(tasks)
    num = read_int('enter the number of the task: ', 1, len(tasks))
    return tasks[num - 1].id


def choose_status():
    statuses = list(Status)
    for index, status in enumerate(statuses, start = 1):
        print(f'{index}: {status.value}')
    num = read_int('enter the number of the new status: ', 1, len(statuses))
    return statuses[num - 1]


def main():
    storage = Storage("tasksFile.json")
    service = Service(storage)

    while True:
        print('''\nenter:
        1 to add a task
        2 to list all the tasks
        3 to update name of a task
        4 to update status
        5 to delete a task
        0 to exit from the menu
        ''')
        menu = read_int('> ', 0, 5)
        tasks = service.list_all()

        if menu in (2, 3, 4, 5) and not tasks:
            print('you have no tasks yet')
            continue

        try:
            match menu:
                case 1:
                    service.add(name = read_non_empty('enter a task: '))
                    print('task was successfully added!')

                case 2:
                    print('list of your tasks:')
                    print_tasks(tasks)

                case 3:
                    task_id = choose_task_id(tasks)
                    new_name = read_non_empty('enter new description for your task: ')
                    service.update_name(task_id = task_id, new_name = new_name)
                    print('task description was successfully changed!')

                case 4:
                    task_id = choose_task_id(tasks)
                    service.update_status(task_id = task_id, new_status = choose_status())
                    print('task status was successfully changed!')

                case 5:
                    service.delete(task_id = choose_task_id(tasks))
                    print('task was successfully deleted!')

                case 0:
                    break
        except TaskNotFoundError as e:
            print(f'error: {e}')
        except ValueError as e:
            print(f'error: {e}')
        except OSError as e:
            print(f'could not save tasks to file: {e}')


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nbye!')
