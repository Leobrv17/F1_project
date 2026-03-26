from __future__ import annotations

from pathlib import Path
from pprint import pprint

from .core import F1Kernel


def build_kernel() -> F1Kernel:
    kernel = F1Kernel(season_name="F1 World Championship")
    plugins_dir = Path(__file__).resolve().parent / "plugins"
    kernel.load_from_directory(plugins_dir, "kernelgp.plugins")
    kernel.instantiate_discovered()
    kernel.activate_all()
    return kernel


def main() -> None:
    kernel = build_kernel()
    pprint(kernel.summary(), sort_dicts=False)
    kernel.shutdown()


if __name__ == "__main__":
    main()
