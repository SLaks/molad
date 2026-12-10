#!/usr/bin/env python3
"""Update or verify the molad package version for a release."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import sys

VERSION_RE = re.compile(r"^\d+\.\d+\.\d+([a-zA-Z0-9.-]+)?$")


def normalize_version(raw: str) -> str:
    version = raw.strip()
    if version.startswith("v"):
        version = version[1:]
    if "+" in version or not VERSION_RE.match(version):
        raise ValueError(
            f"Invalid release version {raw!r}: expected X.Y.Z (optional prerelease, no '+')"
        )
    return version


def update_or_check_pyproject(pyproject_path: Path, version: str, check: bool) -> bool:
    text = pyproject_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)

    in_project = False
    found_version = False
    changed = False
    new_lines: list[str] = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            in_project = stripped == "[project]"
        elif in_project and not found_version:
            match = re.match(r'^(\s*version\s*=\s*")([^"]*)(".*)$', line.rstrip("\r\n"))
            if match:
                found_version = True
                current = match.group(2)
                if check:
                    if current != version:
                        raise ValueError(
                            f"{pyproject_path} has version {current!r}, expected {version!r}"
                        )
                elif current != version:
                    line_ending = "\r\n" if line.endswith("\r\n") else "\n"
                    line = f"{match.group(1)}{version}{match.group(3)}{line_ending}"
                    changed = True
        new_lines.append(line)

    if not found_version:
        raise ValueError(f"Could not find [project] version in {pyproject_path}")

    if changed and not check:
        pyproject_path.write_text("".join(new_lines), encoding="utf-8")

    return changed


def write_github_output(version: str) -> None:
    output_file = os.environ.get("GITHUB_OUTPUT")
    if output_file:
        with Path(output_file).open("a", encoding="utf-8") as fh:
            fh.write(f"version={version}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--version",
        required=True,
        help="Release version (e.g. 0.1.0 or v0.1.0)",
    )
    parser.add_argument(
        "--pyproject",
        type=Path,
        default=Path("pyproject.toml"),
        help="Path to pyproject.toml",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify pyproject.toml matches --version without modifying it",
    )
    args = parser.parse_args(argv)

    try:
        version = normalize_version(args.version)
        changed = update_or_check_pyproject(args.pyproject, version, check=args.check)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    write_github_output(version)
    action = "Verified" if args.check else ("Updated" if changed else "Already at")
    print(f"{action} {args.pyproject} version={version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
