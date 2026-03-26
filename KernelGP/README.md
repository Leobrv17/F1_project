# KernelGP

Micro-kernel Python project for managing an F1 season through dynamically loaded plugins.

## Features

- core kernel with a shared plugin interface
- dynamic plugin discovery from `src/kernelgp/plugins`
- lifecycle handling: registration, activation, unloading and shutdown
- built-in plugins for Grand Prix, Endurance Race, Technical Package and Season Calendar

## Run

```bash
poetry install
poetry run kernelgp
```

## Test

```bash
python -m unittest discover tests
```

If the package is not installed yet, you can also run it directly from the source tree:

```bash
PYTHONPATH=src python -m kernelgp.main
PYTHONPATH=src python -m unittest discover tests
```
