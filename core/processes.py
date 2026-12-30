import psutil


def get_processes():
    processes = []

    for process in psutil.process_iter():
        try:
            memory_info = process.memory_info()

            process_data = {
                "pid": process.pid,
                "name": process.name(),
                "username": process.username(),
                "status": process.status(),
                "ppid": process.ppid(),
                "create_time": process.create_time(),
                "memory_percent": process.memory_percent(),
                "memory_rss": memory_info.rss,
                "memory_vms": memory_info.vms,
                "cpu_percent": process.cpu_percent(),
                "num_threads": process.num_threads(),
            }

            processes.append(process_data)

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess,
        ):
            continue

    return processes


def sort_processes(processes, sort_by="memory_percent", reverse=True):
    allowed_fields = {
        "memory_percent",
        "cpu_percent",
        "pid",
        "name",
    }

    if sort_by not in allowed_fields:
        raise ValueError(f"Unsupported sorting field: {sort_by}")

    return sorted(
        processes,
        key=lambda process: process[sort_by],
        reverse=reverse,
    )


def filter_processes(processes, name=None):
    if name is None:
        return processes

    name = name.lower()

    return [process for process in processes if name in process["name"].lower()]


if __name__ == "__main__":
    print(get_processes())
