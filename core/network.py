import time

import psutil


class NetworkMonitor:
    def __init__(self):
        self.previous_recv = 0
        self.previous_sent = 0
        self.previous_time = None

    def get_network_speed(self):
        current_time = time.time()
        network = psutil.net_io_counters()

        sent = network.bytes_sent
        recv = network.bytes_recv

        if self.previous_time is None:
            self.previous_sent = sent
            self.previous_recv = recv
            self.previous_time = current_time
            return None

        elapsed_time = current_time - self.previous_time

        if elapsed_time <= 0:
            return None

        sent_diff = sent - self.previous_sent
        recv_diff = recv - self.previous_recv

        if sent_diff < 0 or recv_diff < 0:
            self.previous_sent = sent
            self.previous_recv = recv
            self.previous_time = current_time
            return None

        upload_speed = sent_diff / elapsed_time
        download_speed = recv_diff / elapsed_time

        self.previous_sent = sent
        self.previous_recv = recv
        self.previous_time = current_time

        return {"upload": upload_speed, "download": download_speed}


def get_network_info():
    network = psutil.net_io_counters()

    return {
        "bytes_sent": network.bytes_sent,
        "bytes_recv": network.bytes_recv,
        "packets_sent": network.packets_sent,
        "packets_recv": network.packets_recv,
    }


if __name__ == "__main__":
    print(get_network_info())
    nm = NetworkMonitor()
    nm.get_network_speed()
    time.sleep(1)
    print(nm.get_network_speed())
