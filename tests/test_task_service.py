from src import storage
from src.task_service import create_task, list_tasks, delete_task


def setup_test_file(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.json"
    monkeypatch.setattr(storage, "DATA_FILE", test_file)
    return test_file


def test_create_task(tmp_path, monkeypatch):
    setup_test_file(tmp_path, monkeypatch)
    task = create_task("Write report", "pending")
    assert task["id"] == 1
    assert task["title"] == "Write report"
    assert task["status"] == "pending"


def test_delete_task(tmp_path, monkeypatch):
    setup_test_file(tmp_path, monkeypatch)
    task = create_task("Delete me", "pending")
    assert delete_task(task["id"]) is True


def test_list_tasks_filters_status(tmp_path, monkeypatch):
    setup_test_file(tmp_path, monkeypatch)
    create_task("One", "pending")
    create_task("Two", "done")
    done_tasks = list_tasks(status="done")
    assert len(done_tasks) == 1
    assert done_tasks[0]["status"] == "done"
