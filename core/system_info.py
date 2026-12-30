import platform
import socket
from datetime import datetime

import psutil


def get_system_info():
    boot_time = psutil.boot_time()
    uptime_seconds = datetime.now().timestamp() - boot_time

    return {
        "hostname": socket.gethostname(),
        "system": platform.system(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "distribution": platform.freedesktop_os_release().get("PRETTY_NAME"),
        "boot_time": datetime.fromtimestamp(boot_time).isoformat(),
        "uptime_seconds": uptime_seconds,
        "processor": platform.processor(),
    }


if __name__ == "__main__":
    print(get_system_info())
