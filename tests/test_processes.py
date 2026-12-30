import pytest

from core.processes import filter_processes, limit_processes, sort_processes


def test_sort_processes_descending():
    processes = [
        {"pid": 101, "memory_percent": 5.0},
        {"pid": 202, "memory_percent": 15.0},
        {"pid": 303, "memory_percent": 8.0},
    ]

    result = sort_processes(processes)

    assert [process["pid"] for process in result] == [202, 303, 101]


def test_sort_processes_ascending():
    processes = [
        {"pid": 101, "memory_percent": 5.0},
        {"pid": 202, "memory_percent": 15.0},
        {"pid": 303, "memory_percent": 8.0},
    ]

    result = sort_processes(processes, reverse=False)

    assert [process["pid"] for process in result] == [101, 303, 202]


def test_sort_processes_invalid_field():
    processes = [{"pid": 101, "memory_percent": 5.0}]

    with pytest.raises(ValueError):
        sort_processes(processes, sort_by="invalid_field")


def test_filter_processes_by_name():
    processes = [
        {"pid": 101, "name": "firefox"},
        {"pid": 202, "name": "python"},
        {"pid": 303, "name": "Firefox-esr"},
    ]

    result = filter_processes(processes, name="FIREFOX")

    assert [process["pid"] for process in result] == [101, 303]


def test_filter_processes_by_pid():
    processes = [
        {"pid": 101},
        {"pid": 202},
        {"pid": 303},
    ]

    result = filter_processes(processes, pid=202)

    assert [process["pid"] for process in result] == [202]


def test_filter_processes_by_username():
    processes = [
        {"pid": 101, "username": "user"},
        {"pid": 202, "username": "root"},
        {"pid": 303, "username": "user"},
    ]

    result = filter_processes(processes, username="USER")

    assert [process["pid"] for process in result] == [101, 303]


def test_filter_processes_by_status():
    processes = [
        {"pid": 101, "status": "running"},
        {"pid": 202, "status": "sleeping"},
        {"pid": 303, "status": "running"},
    ]

    result = filter_processes(processes, status="RUNNING")

    assert [process["pid"] for process in result] == [101, 303]


def test_filter_processes_without_filters():
    processes = [{"pid": 101}, {"pid": 202}]

    result = filter_processes(processes)

    assert result == processes


def test_limit_processes():
    processes = [
        {"pid": 101},
        {"pid": 202},
        {"pid": 303},
    ]

    result = limit_processes(processes, limit=2)

    assert [process["pid"] for process in result] == [101, 202]


def test_limit_processes_without_limit():
    processes = [{"pid": 101}, {"pid": 202}]

    result = limit_processes(processes)

    assert result == processes


def test_limit_processes_invalid_limit():
    processes = [{"pid": 101}]

    with pytest.raises(ValueError):
        limit_processes(processes, limit=-1)
