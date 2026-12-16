# Task Manager CLI

A command-line task manager written in Python. You can add, list, rename, change the status of and delete tasks. Tasks are saved to a JSON file between runs.

## Requirements

- Python 3.10 or newer (the code uses `match`/`case`)
- No third-party dependencies

## Running

```bash
python3 main.py
```

## Usage

After launch, the menu appears:

```
1 to add a task
2 to list all the tasks
3 to update name of a task
4 to update status
5 to delete a task
0 to exit from the menu
```

Enter a menu number and follow the prompts. To pick a task or a status, enter its number from the list shown.

Example:

```
> 1
enter a task: buy milk
task was successfully added!
> 4
1: buy milk status: pending
enter the number of the task: 1
1: pending
2: in_progress
3: completed
enter the number of the new status: 3
task status was successfully changed!
```

### Task statuses

| Status        | Meaning              |
|---------------|----------------------|
| `pending`     | not started (default) |
| `in_progress` | in progress          |
| `completed`   | done                 |

### Error handling

- If you enter something that is not a number, or a number out of range, the program asks again.
- Empty task names are rejected.
- If there are no tasks, options 2–5 say so.
- Errors when saving to the file are shown as a message, and the program keeps running.
- `Ctrl+C` or `Ctrl+D` exits the program.

## Data storage

Tasks are stored in `tasksFile.json` in the current folder. The file is created automatically on the first save:

```json
[
  {"name": "buy milk", "id": "41ef5f43-3f6c-4439-bb5f-a85e6518b32a", "status": "completed"}
]
```

> If the file is corrupted, the program starts with an empty list and overwrites the file on the next save.

## Project structure

| File         | Purpose |
|--------------|---------|
| `main.py`    | Entry point: menu, user input and its validation |
| `service.py` | Task logic (`Service`) and the `TaskNotFoundError` exception |
| `models.py`  | The `Task` model and the `Status` enum |
| `storage.py` | Loading and saving tasks to JSON (`Storage`) |
