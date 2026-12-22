"""The wheel installs only the connector's own package (CONN-TWENTY-MCP-R007)."""

import tomllib
from fnmatch import fnmatchcase
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.spec("CONN-TWENTY-MCP-R007")
def test_the_package_search_finds_only_the_connector() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    search = project["tool"]["setuptools"]["packages"]["find"]
    assert search["where"] == ["."]
    # The search takes every folder that an include pattern matches; no pattern takes all.
    folders = {path.name for path in ROOT.iterdir() if path.is_dir()}
    assert {"tests", "twenty_mcp"} <= folders
    patterns = search.get("include", ["*"])
    found = {name for name in folders if any(fnmatchcase(name, p) for p in patterns)}
    assert {name for name in found if not name.endswith(".egg-info")} == {"twenty_mcp"}
