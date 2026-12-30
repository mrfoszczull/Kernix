from core.load import get_load_info


def test_get_load_info_returns_dict():
    result = get_load_info()

    assert isinstance(result, dict)


def test_get_load_info_contains_required_fields():
    result = get_load_info()

    expected_fields = ["load_1", "load_5", "load_15"]

    for field in expected_fields:
        assert field in result


def test_get_load_info_returns_numeric_values():
    result = get_load_info()

    for value in result.values():
        assert isinstance(value, (int, float))
        assert value >= 0
