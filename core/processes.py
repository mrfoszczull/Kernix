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
        "memory_rss",
        "memory_vms",
        "cpu_percent",
        "pid",
        "name",
        "username",
        "status",
        "create_time",
        "num_threads",
    }

    if sort_by not in allowed_fields:
        raise ValueError(f"Unsupported sorting field: {sort_by}")

    return sorted(
        processes,
        key=lambda process: process[sort_by],
        reverse=reverse,
    )


def filter_processes(
    processes,
    name=None,
    pid=None,
    username=None,
    status=None,
):
    filtered_processes = list(processes)

    if name is not None:
        name = name.lower()
        filtered_processes = [
            process for process in filtered_processes if name in process["name"].lower()
        ]

    if pid is not None:
        filtered_processes = [
            process for process in filtered_processes if process["pid"] == pid
        ]

    if username is not None:
        username = username.lower()
        filtered_processes = [
            process
            for process in filtered_processes
            if process["username"].lower() == username
        ]

    if status is not None:
        status = status.lower()
        filtered_processes = [
            process
            for process in filtered_processes
            if process["status"].lower() == status
        ]

    return filtered_processes


def limit_processes(processes, limit=None):
    if limit is None:
        return processes

    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 0:
        raise ValueError("Limit must be a non-negative integer")

    return processes[:limit]


if __name__ == "__main__":
    processes = get_processes()

    processes = sort_processes(
        processes,
        sort_by="memory_percent",
        reverse=True,
    )

    processes = limit_processes(processes, limit=10)

    for process in processes:
        print(process)
