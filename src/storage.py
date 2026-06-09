"""File-backed storage helpers."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "tasks.json"


def load_tasks():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)  # TODO: handle malformed JSON safely


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def next_task_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1
