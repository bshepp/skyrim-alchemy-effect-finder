"""The installed package must carry its data files.

An editable install reads the dataset and the web UI straight from the
checkout, so it works even when a built wheel would ship without them.
These tests hold pyproject.toml to the files that are really there.
"""
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "alchemy_helper"


def _declared_files() -> set[Path]:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    package_data = config["tool"]["setuptools"].get("package-data", {})
    declared: set[Path] = set()
    for package, patterns in package_data.items():
        package_dir = ROOT.joinpath(*package.split("."))
        for pattern in patterns:
            declared.update(package_dir.glob(pattern))
    return declared


def test_every_data_file_is_declared_as_package_data():
    data_files = {p for p in PACKAGE.rglob("*")
                  if p.is_file() and p.suffix not in {".py", ".pyc"}}
    assert data_files, "found no data files; is the package where it was?"
    missing = sorted(str(p.relative_to(ROOT)) for p in data_files - _declared_files())
    assert not missing, f"not in [tool.setuptools.package-data]: {missing}"
