"""Utility helpers."""

def normalize_status(value):
    if value is None:
        return "pending"
    value = value.strip().lower()
    if value in ("pending", "in-progress", "done"):
        return value
    return "pending"  # TODO: maybe reject invalid values instead


def parse_task_title(title):
    if not title:
        return ""
    return title.strip()


def is_done(task):
    return task.get("status") == "done"
