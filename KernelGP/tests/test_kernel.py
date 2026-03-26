from __future__ import annotations

from pathlib import Path
import unittest

from kernelgp.core import F1Kernel, PluginType


class KernelTests(unittest.TestCase):
    def setUp(self) -> None:
        self.kernel = F1Kernel(season_name="Test Season")
        plugins_dir = Path(__file__).resolve().parents[1] / "src" / "kernelgp" / "plugins"
        self.kernel.load_from_directory(plugins_dir, "kernelgp.plugins")
        self.kernel.instantiate_discovered()

    def tearDown(self) -> None:
        self.kernel.shutdown()

    def test_dynamic_loading_registers_all_plugins(self) -> None:
        summary = self.kernel.summary()
        self.assertEqual(4, sum(len(items) for items in summary.values()))

    def test_activation_updates_shared_context(self) -> None:
        self.kernel.activate_all()
        self.assertTrue(self.kernel.context.shared_state["grand_prix_ready"])
        self.assertEqual("enabled", self.kernel.context.shared_state["endurance_mode"])
        self.assertTrue(self.kernel.context.shared_state["technical_package_loaded"])
        self.assertEqual(3, self.kernel.context.shared_state["season_calendar_regions"])

    def test_grand_prix_meets_minimum_requirements(self) -> None:
        grand_prix = self.kernel.plugins_by_type(PluginType.GRAND_PRIX)[0]
        data = grand_prix.describe()
        self.assertEqual(3, len(data["sectors"]))
        self.assertTrue(data["mandatory_pit_stop"])
        self.assertEqual("Checkered flag", data["finish_condition"])


if __name__ == "__main__":
    unittest.main()
