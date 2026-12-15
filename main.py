from storage import Storage
from service import Service

def main():
    storage = Storage("tasksFile.json")
    service = Service(storage)

    print('''\nenter:
        1 to add a task
        2 to list all the tasks
        3 to update name of a task
        4 to update status
        5 to delete a task
        ''')
    while True:
        menu = int(input())
        match menu:
            case 1:
                service.add()
                break
            case 2:
                service.list_all()
                break
            case 3:
                service.update_name()
                break
            case 4:
                service.update_status()
                break
            case 5:
                service.delete()
                break

if __name__ == "__main__":
    main()