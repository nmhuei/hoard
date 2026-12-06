#!/usr/bin/env python3
"""Decode the flag stored as ASCII-valued gaps between Git commit times."""

from __future__ import annotations

import argparse
import re
import subprocess
import tempfile
from pathlib import Path


FLAG_RE = re.compile(r"POCTF\{[A-Za-z0-9_.-]+\}")


def solve(bundle: Path) -> str:
    downloads = Path.home() / "Downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ctf_commit_to_memory_", dir=downloads) as tmp:
        repo = Path(tmp) / "repo"
        subprocess.run(
            ["git", "clone", "--quiet", str(bundle.resolve()), str(repo)],
            check=True,
            capture_output=True,
            text=True,
        )
        result = subprocess.run(
            ["git", "-C", str(repo), "log", "--all", "--reverse", "--format=%ct"],
            check=True,
            capture_output=True,
            text=True,
        )

    timestamps = [int(line) for line in result.stdout.splitlines() if line.strip()]
    deltas = [later - earlier for earlier, later in zip(timestamps, timestamps[1:])]
    try:
        decoded = "".join(chr(delta) for delta in deltas)
    except ValueError as exc:
        raise RuntimeError("A timestamp gap was outside the Unicode range") from exc
    matches = FLAG_RE.findall(decoded)
    if len(matches) != 1:
        raise RuntimeError(f"Expected one embedded flag, found {len(matches)}")
    return matches[0]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--bundle",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "challenge"
        / "commits.bundle",
    )
    args = parser.parse_args()
    print(solve(args.bundle))


if __name__ == "__main__":
    main()
