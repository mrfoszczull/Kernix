from textual.containers import Vertical
from textual.widgets import ProgressBar, Static


class CPUWidget(Vertical):
    def compose(self):
        yield Static("CPU", classes="widget-title")
        yield Static("Usage: --", id="cpu-usage")
        yield ProgressBar(total=100, show_eta=False, id="cpu-progress")
        yield Static("Frequency: --", id="cpu-frequency")
        yield Static("Cores: --", id="cpu-cores")
        yield Static("", id="cpu-core-usage")

    def update_data(self, data: dict) -> None:
        usage = data["usage"]
        frequency = data["cpu_freq"]
        core_usage = data["core_usage"]

        self.query_one("#cpu-usage", Static).update(f"Usage: {usage:.1f}%")

        self.query_one("#cpu-progress", ProgressBar).update(progress=usage)

        current_frequency = frequency["current"]

        frequency_text = (
            f"Frequency: {current_frequency:.0f} MHz"
            if current_frequency is not None
            else "Frequency: unavailable"
        )

        self.query_one("#cpu-frequency", Static).update(frequency_text)

        self.query_one("#cpu-cores", Static).update(f"Logical cores: {len(core_usage)}")

        core_text = "  ".join(
            f"C{i}: {value:.0f}%" for i, value in enumerate(core_usage)
        )

        self.query_one("#cpu-core-usage", Static).update(core_text)
