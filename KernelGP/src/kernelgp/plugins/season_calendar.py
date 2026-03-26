from __future__ import annotations

from kernelgp.core import F1Plugin, PluginContext, PluginType


class SeasonCalendarPlugin(F1Plugin):
    name = "global-season-calendar"
    version = "1.0.0"
    plugin_type = PluginType.SEASON_CALENDAR

    def __init__(self) -> None:
        super().__init__()
        self.calendar = {
            "Europe": {
                "Italy": ["Monza", "Imola"],
                "United Kingdom": ["Silverstone"],
            },
            "Asia": {
                "Japan": ["Suzuka"],
                "Singapore": ["Marina Bay"],
            },
            "Middle East": {
                "Bahrain": ["Sakhir"],
                "United Arab Emirates": ["Yas Marina"],
            },
        }

    def setup(self, context: PluginContext) -> None:
        context.shared_state["season_calendar_regions"] = len(self.calendar)

    def teardown(self) -> None:
        return None

    def describe(self) -> dict[str, object]:
        return {
            "name": self.name,
            "version": self.version,
            "calendar": self.calendar,
        }


def get_plugin() -> SeasonCalendarPlugin:
    return SeasonCalendarPlugin()
