from __future__ import annotations

from kernelgp.core import F1Plugin, PluginContext, PluginType


class EnduranceRacePlugin(F1Plugin):
    name = "24h-endurance"
    version = "1.0.0"
    plugin_type = PluginType.ENDURANCE_RACE

    def __init__(self) -> None:
        super().__init__()
        self.track_length_km = 13.626
        self.lap_target = 380
        self.failure_risk = "high"
        self.component_damage_multiplier = 1.8
        self.reward = "Prestige technical package tier"

    def setup(self, context: PluginContext) -> None:
        context.shared_state["endurance_mode"] = "enabled"

    def teardown(self) -> None:
        return None

    def describe(self) -> dict[str, object]:
        return {
            "name": self.name,
            "version": self.version,
            "track_length_km": self.track_length_km,
            "lap_target": self.lap_target,
            "failure_risk": self.failure_risk,
            "component_damage_multiplier": self.component_damage_multiplier,
            "reward": self.reward,
        }


def get_plugin() -> EnduranceRacePlugin:
    return EnduranceRacePlugin()
