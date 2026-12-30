from core.cpu import get_cpu_info
from core.disk import get_disk_info
from core.load import get_load_info
from core.memory import get_memory_info
from core.network import get_network_info
from core.network_interfaces import get_network_interfaces
from core.processes import get_processes
from core.system_info import get_system_info
from core.users import get_users_info


def get_system_data():
    return {
        "cpu": get_cpu_info(),
        "memory": get_memory_info(),
        "disk": get_disk_info(),
        "network": get_network_info(),
        "load": get_load_info(),
        "processes": get_processes(),
        "system": get_system_info(),
        "users": get_users_info(),
        "network_interfaces": get_network_interfaces(),
    }


if __name__ == "__main__":
    print(get_system_data())
