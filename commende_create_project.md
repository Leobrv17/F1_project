# Project Creation Guide

## 1. Create a new Poetry project

```bash
poetry new project_name
```

This command creates a new Python project with the standard Poetry structure.

## 2. Move into the project folder

```bash
cd project_name
```

## 3. Add dependencies

```bash
poetry add package_name
```

Example:

```bash
poetry add requests
```

## 4. Install the project environment

```bash
poetry install
```

This command installs the project dependencies and prepares the virtual environment.

## 5. Define a runnable script in `pyproject.toml`

Add a script entry in the `[tool.poetry.scripts]` section:

```toml
[tool.poetry.scripts]
game = "project_name.main:main"
```

Format:

```text
command_name = "module_name.file_name:method_name"
```

Example:

```text
game = "f1_project.main:main"
```

## 6. Run the project

```bash
poetry run game
```

This runs the method declared in `pyproject.toml`.
