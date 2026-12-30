from core.users import get_users_info


def test_get_users_info_returns_list():
    result = get_users_info()

    assert isinstance(result, list)


def test_get_users_info_returns_dicts():
    result = get_users_info()

    for user in result:
        assert isinstance(user, dict)


def test_get_users_info_contains_required_fields():
    result = get_users_info()

    expected_fields = [
        "username",
        "terminal",
        "host",
        "started",
    ]

    for user in result:
        for field in expected_fields:
            assert field in user


def test_get_users_info_has_valid_usernames():
    result = get_users_info()

    for user in result:
        assert isinstance(user["username"], str)
        assert user["username"] != ""
