import psutil


def get_users_info():
    users_info = []

    for user in psutil.users():
        user_info = {
            "username": user.name,
            "terminal": user.terminal,
            "host": user.host,
            "started": user.started,
        }

        users_info.append(user_info)

    return users_info


if __name__ == "__main__":
    print(get_users_info())
