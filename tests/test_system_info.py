from core.system_info import get_system_info


def test_get_system_info_returns_dict():
    result = get_system_info()

    assert isinstance(result, dict)


def test_get_system_info_contains_required_fields():
    result = get_system_info()

    expected_fields = [
        "hostname",
        "system",
        "kernel",
        "architecture",
        "distribution",
        "boot_time",
        "uptime_seconds",
        "processor",
    ]

    for field in expected_fields:
        assert field in result


def test_get_system_info_has_valid_uptime():
    result = get_system_info()

    assert result["uptime_seconds"] >= 0


def test_get_system_info_has_hostname():
    result = get_system_info()

    assert result["hostname"] != ""
