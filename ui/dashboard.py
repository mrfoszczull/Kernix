import asyncio
from typing import ClassVar

from textual.app import App, ComposeResult
from textual.containers import Grid, Vertical
from textual.widgets import Footer, Header

from core.system import get_system_data
from ui.themes.kernix import kernix_theme
from ui.widgets.cpu import CPUWidget
from ui.widgets.disk import DiskWidget
from ui.widgets.memory import MemoryWidget
from ui.widgets.network import NetworkWidget
from ui.widgets.processes import ProcessesWidget


class KernixApp(App):
    TITLE = "Kernix"
    SUB_TITLE = "System Monitor"

    CSS_PATH = "styles.tcss"

    BINDINGS: ClassVar = [
        ("q", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="dashboard"):
            with Grid(id="system-overview"):
                yield CPUWidget(id="cpu-panel")
                yield MemoryWidget(id="memory-panel")
                yield DiskWidget(id="disk-panel")
                yield NetworkWidget(id="network-panel")

            yield ProcessesWidget(id="processes-panel")

        yield Footer()

    def on_mount(self) -> None:
        self.register_theme(kernix_theme)
        self.theme = "ansi-dark"

        self.set_interval(2, self.refresh_system_data)
        self.refresh_system_data()

    def refresh_system_data(self) -> None:
        self.run_worker(
            self.load_system_data(),
            name="system-data",
            group="system-data",
            exclusive=True,
        )

    async def load_system_data(self) -> None:
        data = await asyncio.to_thread(get_system_data)

        self.query_one(CPUWidget).update_data(data["cpu"])
        self.query_one(MemoryWidget).update_data(data["memory"])
        self.query_one(DiskWidget).update_data(data["disk"])

        self.query_one(NetworkWidget).update_data(
            data["network"],
            data["network_interfaces"],
        )

        self.query_one(ProcessesWidget).update_data(data["processes"])


if __name__ == "__main__":
    KernixApp().run()
