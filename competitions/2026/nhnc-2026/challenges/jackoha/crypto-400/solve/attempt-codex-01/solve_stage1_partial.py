#!/usr/bin/env python3
import os
import sys

import solve_stage1


def main():
    chunk_dir = "solve/attempt-codex-01/stage1_chunks"
    parts = []
    for name in sorted(os.listdir(chunk_dir)):
        if name.startswith("chunk_") and name.endswith(".txt"):
            parts.append(open(os.path.join(chunk_dir, name), "r", encoding="utf-8").read())
    text = "".join(parts)
    cut = text.rfind("]")
    if cut == -1:
        print("no complete pair boundary")
        return 1
    prefix = text[:cut + 1]
    if prefix.count("[") > prefix.count("]"):
        prefix += "]"
    path = "solve/attempt-codex-01/stage1_partial_output.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(prefix)
    old = solve_stage1.DATA
    solve_stage1.DATA = path
    try:
        return solve_stage1.main()
    finally:
        solve_stage1.DATA = old


if __name__ == "__main__":
    raise SystemExit(main())
