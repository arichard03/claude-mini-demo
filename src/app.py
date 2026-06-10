"""Very small CLI for task operations."""

from src.task_service import list_tasks, create_task, delete_task


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(f"[{task['id']}] {task['title']} ({task['status']})")


def main():
    print("Task demo")
    print("1. List tasks")
    print("2. Add task")
    print("3. Delete task")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        status = input("Optional status filter: ").strip()
        status = status or None
        print_tasks(list_tasks(status=status))
    elif choice == "2":
        title = input("Task title: ")
        status = input("Status [pending|in-progress|done]: ").strip() or None
        try:
            task = create_task(title, status)
        except ValueError as exc:
            print("Task creation failed:", exc)
        else:
            print("Created:", task)
    elif choice == "3":
        raw_id = input("Task id to delete: ").strip()
        try:
            deleted = delete_task(int(raw_id))
        except ValueError:
            print("Invalid task id")
        else:
            print("Deleted" if deleted else "Not found")
    else:
        print("Unknown option")


if __name__ == "__main__":
    main()
