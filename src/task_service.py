"""Core task operations."""

from src.storage import load_tasks, save_tasks, next_task_id
from src.utils import normalize_status, parse_task_title


def list_tasks(status=None):
    tasks = load_tasks()
    if status is None:
        return tasks
    status = normalize_status(status)
    return [t for t in tasks if t.get("status") == status]


def create_task(title, status=None):
    clean_title = parse_task_title(title)
    if not clean_title:
        raise ValueError("Task title must not be empty")

    tasks = load_tasks()
    task = {
        "id": next_task_id(tasks),
        "title": clean_title,
        "status": normalize_status(status),
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def delete_task(task_id):
    if not isinstance(task_id, int):
        raise ValueError("task_id must be an integer")

    tasks = load_tasks()
    remaining = [t for t in tasks if t["id"] != task_id]
    if len(remaining) == len(tasks):
        return False  # nothing matched; avoid an unnecessary write

    save_tasks(remaining)
    return True
