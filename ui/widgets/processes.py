from typing import ClassVar

from textual.containers import Vertical
from textual.widgets import DataTable, Static


class ProcessesWidget(Vertical):
    BINDINGS: ClassVar = [
        ("c", "sort_cpu", "Sort CPU"),
        ("m", "sort_memory", "Sort RAM"),
        ("p", "sort_pid", "Sort PID"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.processes = []
        self.sort_by = "cpu_percent"
        self.reverse = True

    def compose(self):
        yield Static("PROCESSES", classes="widget-title")
        yield Static(
            "Sort: CPU [C] | RAM [M] | PID [P]",
            id="processes-info",
        )
        yield DataTable(
            id="processes-table",
            cursor_type="row",
            zebra_stripes=True,
        )

    def on_mount(self) -> None:
        table = self.query_one("#processes-table", DataTable)

        table.add_columns(
            "PID",
            "PROCESS",
            "USER",
            "CPU %",
            "MEM %",
            "RSS",
            "STATUS",
        )

    def update_data(self, data: list[dict]) -> None:
        self.processes = data
        self.refresh_table()

    def refresh_table(self) -> None:
        table = self.query_one("#processes-table", DataTable)
        table.clear()

        sorted_processes = sorted(
            self.processes,
            key=lambda process: process[self.sort_by],
            reverse=self.reverse,
        )

        for process in sorted_processes[:30]:
            memory_rss = process["memory_rss"] / (1024**2)

            table.add_row(
                str(process["pid"]),
                process["name"] or "Unknown",
                process["username"] or "Unknown",
                f"{process['cpu_percent']:.1f}",
                f"{process['memory_percent']:.1f}",
                f"{memory_rss:.1f} MiB",
                process["status"],
                key=str(process["pid"]),
            )

        self.query_one("#processes-info", Static).update(
            f"Processes: {len(self.processes)} | "
            f"Showing: {min(len(self.processes), 30)} | "
            f"Sort: {self.sort_by.replace('_', ' ').upper()}"
        )

    def action_sort_cpu(self) -> None:
        self.sort_by = "cpu_percent"
        self.reverse = True
        self.refresh_table()

    def action_sort_memory(self) -> None:
        self.sort_by = "memory_percent"
        self.reverse = True
        self.refresh_table()

    def action_sort_pid(self) -> None:
        self.sort_by = "pid"
        self.reverse = False
        self.refresh_table()
