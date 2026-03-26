from __future__ import annotations

from dataclasses import asdict, dataclass

from kernelgp.core import F1Plugin, PluginContext, PluginType


@dataclass(slots=True)
class Sector:
    name: str
    challenge: str
    tire_wear: int
    fuel_consumption: int


class GrandPrixPlugin(F1Plugin):
    name = "standard-grand-prix"
    version = "1.0.0"
    plugin_type = PluginType.GRAND_PRIX

    def __init__(self) -> None:
        super().__init__()
        self.sectors = [
            Sector("S1", "Fast chicane", tire_wear=4, fuel_consumption=3),
            Sector("S2", "Hairpin and traction zone", tire_wear=6, fuel_consumption=4),
            Sector("S3", "High-speed final sector", tire_wear=5, fuel_consumption=5),
        ]
        self.mandatory_pit_stop = True
        self.finish_condition = "Checkered flag"

    def setup(self, context: PluginContext) -> None:
        context.shared_state["grand_prix_ready"] = True

    def teardown(self) -> None:
        return None

    def describe(self) -> dict[str, object]:
        return {
            "name": self.name,
            "version": self.version,
            "sectors": [asdict(sector) for sector in self.sectors],
            "mandatory_pit_stop": self.mandatory_pit_stop,
            "finish_condition": self.finish_condition,
        }


def get_plugin() -> GrandPrixPlugin:
    return GrandPrixPlugin()
