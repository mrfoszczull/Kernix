from textual.containers import Vertical
from textual.widgets import Static


class DiskWidget(Vertical):
    def compose(self):
        yield Static("DISK", classes="widget-title")
        yield Static("", id="disk-partitions")

    def update_data(self, data: list[dict]) -> None:
        lines = []

        for partition in data:
            mountpoint = partition["mountpoint"]
            device = partition["device"]
            total = partition["total"]
            used = partition["used"]
            free = partition["free"]
            percent = partition["percent"]

            lines.append(
                f"{mountpoint} ({device})\n"
                f"Used: {used:.1f} / {total:.1f} GiB "
                f"({percent:.1f}%)\n"
                f"Free: {free:.1f} GiB"
            )

        self.query_one("#disk-partitions", Static).update("\n\n".join(lines))
