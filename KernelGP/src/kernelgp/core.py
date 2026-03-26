from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from importlib import import_module
from pathlib import Path
from types import ModuleType
from typing import Any
import pkgutil


class PluginType(str, Enum):
    GRAND_PRIX = "grand_prix"
    ENDURANCE_RACE = "endurance_race"
    TECHNICAL_PACKAGE = "technical_package"
    SEASON_CALENDAR = "season_calendar"


@dataclass(slots=True)
class PluginContext:
    season_name: str
    shared_state: dict[str, Any] = field(default_factory=dict)


class F1Plugin(ABC):
    name: str
    version: str
    plugin_type: PluginType

    def __init__(self) -> None:
        self._active = False

    @abstractmethod
    def setup(self, context: PluginContext) -> None:
        """Prepare the plugin to be used by the kernel."""

    @abstractmethod
    def teardown(self) -> None:
        """Release resources before the plugin is unloaded."""

    @abstractmethod
    def describe(self) -> dict[str, Any]:
        """Return a serializable description of the plugin."""

    @property
    def is_active(self) -> bool:
        return self._active

    def activate(self, context: PluginContext) -> None:
        self.setup(context)
        self._active = True

    def deactivate(self) -> None:
        if self._active:
            self.teardown()
            self._active = False


class F1Kernel:
    def __init__(self, season_name: str) -> None:
        self.context = PluginContext(season_name=season_name)
        self._plugins: dict[str, F1Plugin] = {}
        self._modules: dict[str, ModuleType] = {}

    def register(self, plugin: F1Plugin) -> None:
        if plugin.name in self._plugins:
            raise ValueError(f"Plugin '{plugin.name}' is already registered.")
        self._plugins[plugin.name] = plugin

    def discover(self, package: str = "kernelgp.plugins") -> list[str]:
        module = import_module(package)
        if not hasattr(module, "__path__"):
            raise ValueError(f"Package '{package}' does not expose a __path__.")

        discovered: list[str] = []
        for module_info in pkgutil.iter_modules(module.__path__):
            if module_info.name.startswith("_"):
                continue
            full_name = f"{package}.{module_info.name}"
            self._modules[full_name] = import_module(full_name)
            discovered.append(full_name)
        return discovered

    def load_from_directory(self, directory: Path, package_prefix: str) -> list[str]:
        discovered: list[str] = []
        for file_path in sorted(directory.glob("*.py")):
            if file_path.name.startswith("_"):
                continue
            module_name = f"{package_prefix}.{file_path.stem}"
            self._modules[module_name] = import_module(module_name)
            discovered.append(module_name)
        return discovered

    def instantiate_discovered(self) -> None:
        for module in self._modules.values():
            factory = getattr(module, "get_plugin", None)
            if callable(factory):
                self.register(factory())

    def activate_all(self) -> None:
        for plugin in self._plugins.values():
            plugin.activate(self.context)

    def unload(self, plugin_name: str) -> None:
        plugin = self._plugins.pop(plugin_name)
        plugin.deactivate()

    def shutdown(self) -> None:
        for plugin in list(self._plugins.values()):
            plugin.deactivate()

    def plugins_by_type(self, plugin_type: PluginType) -> list[F1Plugin]:
        return [
            plugin for plugin in self._plugins.values() if plugin.plugin_type == plugin_type
        ]

    def summary(self) -> dict[str, list[dict[str, Any]]]:
        data: dict[str, list[dict[str, Any]]] = {}
        for plugin in self._plugins.values():
            key = plugin.plugin_type.value
            data.setdefault(key, []).append(plugin.describe())
        return data
