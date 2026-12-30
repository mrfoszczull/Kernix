from textual.containers import Vertical
from textual.widgets import ProgressBar, Static


class MemoryWidget(Vertical):
    def compose(self):
        yield Static("MEMORY", classes="widget-title")

        yield Static("RAM: --", id="memory-usage")
        yield ProgressBar(total=100, show_eta=False, id="memory-progress")
        yield Static("Available: --", id="memory-available")

        yield Static("SWAP: --", id="swap-usage")
        yield ProgressBar(total=100, show_eta=False, id="swap-progress")
        yield Static("Free: --", id="swap-free")

    def update_data(self, data: dict) -> None:
        memory = data["memory"]
        swap = data["swap_memory"]

        self.query_one("#memory-usage", Static).update(
            f"RAM: {memory['used_memory']:.2f} / "
            f"{memory['total_memory']:.2f} GiB "
            f"({memory['percent_memory']:.1f}%)"
        )

        self.query_one("#memory-progress", ProgressBar).update(
            progress=memory["percent_memory"]
        )

        self.query_one("#memory-available", Static).update(
            f"Available: {memory['available_memory']:.2f} GiB"
        )

        self.query_one("#swap-usage", Static).update(
            f"Swap: {swap['used_memory']:.2f} / "
            f"{swap['total_memory']:.2f} GiB "
            f"({swap['percent_memory']:.1f}%)"
        )

        self.query_one("#swap-progress", ProgressBar).update(
            progress=swap["percent_memory"]
        )

        self.query_one("#swap-free", Static).update(
            f"Free: {swap['free_memory']:.2f} GiB"
        )
