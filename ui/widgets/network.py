import time

from textual.containers import Vertical
from textual.widgets import Static


class NetworkWidget(Vertical):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.previous_sent = None
        self.previous_recv = None
        self.previous_time = None

    def compose(self):
        yield Static("NETWORK", classes="widget-title")
        yield Static("Interface: --", id="network-interface")
        yield Static("Download: --", id="network-download")
        yield Static("Upload: --", id="network-upload")
        yield Static("Received: --", id="network-received")
        yield Static("Sent: --", id="network-sent")
        yield Static("Packets: --", id="network-packets")

    @staticmethod
    def format_speed(bytes_per_second: float) -> str:
        units = ["B/s", "KiB/s", "MiB/s", "GiB/s"]
        value = bytes_per_second

        for unit in units:
            if value < 1024:
                return f"{value:.1f} {unit}"
            value /= 1024

        return f"{value:.1f} GiB/s"

    @staticmethod
    def format_bytes(value: int) -> str:
        units = ["B", "KiB", "MiB", "GiB", "TiB"]
        size = float(value)

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} PiB"

    def update_data(
        self,
        data: dict,
        interfaces: list[dict],
    ) -> None:
        current_time = time.monotonic()

        sent = data["bytes_sent"]
        received = data["bytes_recv"]

        if self.previous_time is None:
            upload_speed = 0.0
            download_speed = 0.0
        else:
            elapsed = current_time - self.previous_time

            if elapsed > 0:
                upload_speed = max(0, sent - self.previous_sent) / elapsed

                download_speed = max(0, received - self.previous_recv) / elapsed
            else:
                upload_speed = 0.0
                download_speed = 0.0

        self.previous_sent = sent
        self.previous_recv = received
        self.previous_time = current_time

        active_interfaces = [
            interface
            for interface in interfaces
            if interface["is_up"] and interface["name"] != "lo"
        ]

        if active_interfaces:
            interface = active_interfaces[0]
            ipv4 = next(
                (
                    address["address"]
                    for address in interface["addresses"]
                    if address["family"] == "IPv4"
                ),
                "No IPv4",
            )

            interface_text = (
                f"Interface: {interface['name']} ({interface['speed']} Mbps) | {ipv4}"
            )
        else:
            interface_text = "Interface: No active interface"

        self.query_one("#network-interface", Static).update(interface_text)

        self.query_one("#network-download", Static).update(
            f"Download: {self.format_speed(download_speed)}"
        )

        self.query_one("#network-upload", Static).update(
            f"Upload: {self.format_speed(upload_speed)}"
        )

        self.query_one("#network-received", Static).update(
            f"Received: {self.format_bytes(received)}"
        )

        self.query_one("#network-sent", Static).update(
            f"Sent: {self.format_bytes(sent)}"
        )

        self.query_one("#network-packets", Static).update(
            f"Packets: ↓ {data['packets_recv']:,} | ↑ {data['packets_sent']:,}"
        )
