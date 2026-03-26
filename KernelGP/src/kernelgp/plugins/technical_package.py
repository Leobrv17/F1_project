from __future__ import annotations

from kernelgp.core import F1Plugin, PluginContext, PluginType


class TechnicalPackagePlugin(F1Plugin):
    name = "factory-technical-package"
    version = "1.0.0"
    plugin_type = PluginType.TECHNICAL_PACKAGE

    def __init__(self) -> None:
        super().__init__()
        self.package = {
            "aerodynamics": {
                "front_wing": "High downforce front wing",
                "rear_wing_drs": "Low-drag DRS wing",
                "sidepods": "Slim cooling sidepods",
                "floor": "Ground effect floor",
            },
            "mechanics": {
                "power_unit": "Hybrid V6 turbo",
                "front_suspension": "Push-rod front suspension",
                "rear_suspension": "Pull-rod rear suspension",
                "braking_system": "Carbon braking system",
            },
            "safety_and_tires": {
                "halo": "Titanium halo",
                "tires": ["Soft", "Medium", "Hard"],
            },
            "accessories": {
                "steering_wheel": "Multi-function steering wheel",
                "onboard_camera": "4K telemetry camera",
            },
        }

    def setup(self, context: PluginContext) -> None:
        context.shared_state["technical_package_loaded"] = True

    def teardown(self) -> None:
        return None

    def describe(self) -> dict[str, object]:
        return {
            "name": self.name,
            "version": self.version,
            "package": self.package,
        }


def get_plugin() -> TechnicalPackagePlugin:
    return TechnicalPackagePlugin()
