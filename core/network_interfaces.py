import socket

import psutil


def get_network_interfaces():
    interfaces = psutil.net_if_addrs()
    interface_stats = psutil.net_if_stats()
    interfaces_info = []

    for interface_name in interfaces:
        stats = interface_stats.get(interface_name)

        if stats is None:
            continue

        interface_data = {
            "name": interface_name,
            "is_up": stats.isup,
            "speed": stats.speed,
            "mtu": stats.mtu,
            "addresses": get_interface_addresses(interface_name),
        }

        interfaces_info.append(interface_data)

    return interfaces_info


def get_interface_addresses(interface_name):
    interfaces = psutil.net_if_addrs()
    addresses = interfaces.get(interface_name, [])
    addresses_info = []

    for address in addresses:
        if address.family == socket.AF_INET:
            address_data = {
                "family": "IPv4",
                "address": address.address,
                "netmask": address.netmask,
                "broadcast": address.broadcast,
            }
            addresses_info.append(address_data)
        elif address.family == socket.AF_INET6:
            address_data = {
                "family": "IPv6",
                "address": address.address,
                "netmask": address.netmask,
                "broadcast": address.broadcast,
            }
            addresses_info.append(address_data)
        elif address.family == psutil.AF_LINK:
            address_data = {
                "family": "MAC",
                "address": address.address,
            }
            addresses_info.append(address_data)
    return addresses_info


if __name__ == "__main__":
    print(get_network_interfaces())
