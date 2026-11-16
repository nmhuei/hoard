#!/usr/bin/env python3
"""Recover the flag by XORing the three relevant .pyc constants."""

from __future__ import annotations

import argparse
import itertools
import marshal
import re
import types
from pathlib import Path


FLAG_RE = re.compile(rb"POCTF\{[A-Za-z0-9_.-]+\}")


def solve(path: Path) -> tuple[str, tuple[int, int, int]]:
    data = path.read_bytes()
    if len(data) <= 16:
        raise ValueError("Input is too short to contain a standard .pyc header")
    module = marshal.loads(data[16:])
    if not isinstance(module, types.CodeType):
        raise ValueError("Marshalled payload is not a Python code object")
    check = next(
        (item for item in module.co_consts
         if isinstance(item, types.CodeType) and item.co_name == "check"),
        None,
    )
    if check is None:
        raise ValueError("Could not find the check() code object")
    constants = [value for value in check.co_consts if isinstance(value, bytes)]
    candidates = []
    for indexes in itertools.combinations(range(len(constants)), 3):
        selected = [constants[index] for index in indexes]
        if len({len(value) for value in selected}) != 1:
            continue
        decoded = bytes(a ^ b ^ c for a, b, c in zip(*selected))
        match = FLAG_RE.search(decoded)
        if match:
            candidates.append((match.group().decode("ascii"), indexes))
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one flag-producing triple, found {len(candidates)}")
    return candidates[0]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "pyc",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "challenge" / "program.pyc",
    )
    args = parser.parse_args()
    flag, indexes = solve(args.pyc)
    print(f"XOR byte-constant indexes (zero-based): {indexes}")
    print(flag)


if __name__ == "__main__":
    main()
