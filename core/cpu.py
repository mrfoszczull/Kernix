import psutil


def get_cpu_info():
    cpu_usage = psutil.cpu_percent(interval=None)
    core_usage = psutil.cpu_percent(interval=None, percpu=True)
    cpu_freq = psutil.cpu_freq()

    if cpu_freq is not None:
        current = cpu_freq.current
        min_freq = cpu_freq.min
        max_freq = cpu_freq.max
    else:
        current = None
        min_freq = None
        max_freq = None

    return {
        "usage": cpu_usage,
        "core_usage": core_usage,
        "cpu_freq": {
            "current": current,
            "min": min_freq,
            "max": max_freq,
        },
    }


if __name__ == "__main__":
    print(get_cpu_info())
