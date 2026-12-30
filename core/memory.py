from math import pow

import psutil


def bytes_to_gib(byte_count):
    gib = byte_count / pow(1024, 3)
    return gib


def get_memory_info():
    memory = psutil.virtual_memory()
    swap_memory = psutil.swap_memory()

    return {
        "memory": {
            "total_memory": bytes_to_gib(memory.total),
            "available_memory": bytes_to_gib(memory.available),
            "used_memory": bytes_to_gib(memory.used),
            "percent_memory": memory.percent,
        },
        "swap_memory": {
            "total_memory": bytes_to_gib(swap_memory.total),
            "used_memory": bytes_to_gib(swap_memory.used),
            "free_memory": bytes_to_gib(swap_memory.free),
            "percent_memory": swap_memory.percent,
        },
    }


if __name__ == "__main__":
    print(get_memory_info())
    print(bytes_to_gib(32662605824))
