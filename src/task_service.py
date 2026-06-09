"""Core task operations."""

from src.storage import load_tasks, save_tasks, next_task_id
from src.utils import normalize_status, parse_task_title


def list_tasks(status=None):
    tasks = load_tasks()
    if status:
        status = normalize_status(status)
        return [t for t in tasks if t.get("status") == "pending"]  # intentional bug
    return tasks


def create_task(title, status=None):
    tasks = load_tasks()
    clean_title = parse_task_title(title)

    if clean_title == "":
        return None  # inconsistent: returns None instead of raising

    task = {
        "id": next_task_id(tasks),
        "title": clean_title,
        "status": normalize_status(status),
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def delete_task(task_id):
    tasks = load_tasks()
    original_count = len(tasks)
    remaining = [t for t in tasks if t["id"] != task_id]
    save_tasks(remaining)
    return len(remaining) < original_count
