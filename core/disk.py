import psutil

from core.memory import bytes_to_gib


def get_disk_info():
    partitions = psutil.disk_partitions()

    disk_info = []

    for partition in partitions:
        mountpoint = partition.mountpoint

        try:
            disk_usage = psutil.disk_usage(mountpoint)
        except OSError:
            continue

        disk_data = {
            "device": partition.device,
            "mountpoint": partition.mountpoint,
            "fstype": partition.fstype,
            "total": bytes_to_gib(disk_usage.total),
            "used": bytes_to_gib(disk_usage.used),
            "free": bytes_to_gib(disk_usage.free),
            "percent": disk_usage.percent,
        }
        disk_info.append(disk_data)

    return disk_info


if __name__ == "__main__":
    print(get_disk_info())
