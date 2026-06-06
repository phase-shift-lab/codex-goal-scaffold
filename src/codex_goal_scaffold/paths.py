from __future__ import annotations

import re
from pathlib import Path


PROJECT_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def validate_project_name(project_name: str) -> None:
    """Reject path traversal and names that produce unclear package metadata."""
    if project_name in {"", ".", ".."}:
        raise ValueError("project name must be a plain directory name")
    if Path(project_name).name != project_name:
        raise ValueError("project name must not include path separators")
    if not PROJECT_NAME_RE.match(project_name):
        raise ValueError(
            "project name must start with a letter or number and contain only letters, numbers, dots, underscores, or hyphens"
        )


def package_name_from_project(project_name: str) -> str:
    package_name = re.sub(r"[^A-Za-z0-9_]+", "_", project_name.strip().lower())
    package_name = re.sub(r"_+", "_", package_name).strip("_")
    if not package_name:
        package_name = "app"
    if package_name[0].isdigit():
        package_name = f"_{package_name}"
    return package_name


def relpath_to_parts(relative_path: str) -> tuple[str, ...]:
    return tuple(part for part in relative_path.split("/") if part)
