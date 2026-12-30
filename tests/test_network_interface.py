from core.network_interfaces import (
    get_interface_addresses,
    get_network_interfaces,
)


def test_get_network_interfaces_returns_list():
    result = get_network_interfaces()

    assert isinstance(result, list)


def test_get_network_interfaces_contains_required_fields():
    result = get_network_interfaces()

    expected_fields = [
        "name",
        "is_up",
        "speed",
        "mtu",
        "addresses",
    ]

    for interface in result:
        for field in expected_fields:
            assert field in interface


def test_get_network_interfaces_has_valid_data():
    result = get_network_interfaces()

    for interface in result:
        assert isinstance(interface["name"], str)
        assert isinstance(interface["is_up"], bool)
        assert isinstance(interface["speed"], int)
        assert isinstance(interface["mtu"], int)
        assert isinstance(interface["addresses"], list)


def test_get_interface_addresses_returns_list():
    result = get_interface_addresses("nonexistent_interface")

    assert isinstance(result, list)
    assert result == []


def test_get_interface_addresses_contains_required_fields():
    interfaces = get_network_interfaces()

    for interface in interfaces:
        addresses = get_interface_addresses(interface["name"])

        for address in addresses:
            assert "family" in address
            assert "address" in address


def test_get_interface_addresses_has_valid_families():
    interfaces = get_network_interfaces()

    allowed_families = {"IPv4", "IPv6", "MAC"}

    for interface in interfaces:
        addresses = get_interface_addresses(interface["name"])

        for address in addresses:
            assert address["family"] in allowed_families
