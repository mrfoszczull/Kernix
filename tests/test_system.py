from core.system import get_system_data


def test_get_system_data_returns_dict():
    result = get_system_data()

    assert isinstance(result, dict)


def test_get_system_data_contains_required_fields():
    result = get_system_data()

    expected_fields = {
        "cpu",
        "memory",
        "disk",
        "network",
        "load",
        "processes",
        "system",
        "users",
        "network_interfaces",
    }

    assert expected_fields.issubset(result.keys())


def test_get_system_data_has_valid_data_types():
    result = get_system_data()

    assert isinstance(result["cpu"], dict)
    assert isinstance(result["memory"], dict)
    assert isinstance(result["disk"], list)
    assert isinstance(result["network"], dict)
    assert isinstance(result["load"], dict)
    assert isinstance(result["processes"], list)
    assert isinstance(result["system"], dict)
    assert isinstance(result["users"], list)
    assert isinstance(result["network_interfaces"], list)
