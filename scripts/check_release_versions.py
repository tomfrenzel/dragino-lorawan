"""Check that the package version agrees with Release Please and uv.lock."""

import json
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    release = json.loads((ROOT / ".release-please-manifest.json").read_text())
    packages = [
        package
        for package in lock["package"]
        if package["name"] == project["project"]["name"]
    ]
    if len(packages) != 1:
        raise SystemExit("Expected exactly one root project in uv.lock")

    versions = {
        ".release-please-manifest.json": release["."],
        "pyproject.toml": project["project"]["version"],
        "uv.lock": packages[0]["version"],
    }
    if len(set(versions.values())) != 1:
        raise SystemExit(f"Package versions disagree: {versions}")
    print(f"All package versions agree: {versions['pyproject.toml']}")


if __name__ == "__main__":
    main()
