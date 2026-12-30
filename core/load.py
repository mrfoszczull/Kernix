import psutil


def get_load_info():
    load_1, load_5, load_15 = psutil.getloadavg()

    return {
        "load_1": load_1,
        "load_5": load_5,
        "load_15": load_15,
    }


if __name__ == "__main__":
    print(get_load_info())
