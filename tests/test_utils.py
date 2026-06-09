from src.utils import normalize_status, parse_task_title, is_done


def test_normalize_status_known_value():
    assert normalize_status("DONE") == "done"


def test_parse_task_title_trims_spaces():
    assert parse_task_title("  hello  ") == "hello"


def test_is_done_true():
    assert is_done({"status": "done"}) is True
