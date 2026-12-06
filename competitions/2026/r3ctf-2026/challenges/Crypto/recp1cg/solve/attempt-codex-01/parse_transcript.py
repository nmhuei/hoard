#!/usr/bin/env python3
from __future__ import annotations

import ast
import re
import sys


def grab(name: str, text: str):
    m = re.search(rf"^{re.escape(name)} = (.+)$", text, re.M)
    if not m:
        raise SystemExit(f"missing {name}")
    return ast.literal_eval(m.group(1))


def main():
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, "r", encoding="utf-8").read()
    names = ["p", "a", "b", "Delta", "G", "states"]
    with open(dst, "w", encoding="utf-8") as f:
        for name in names:
            f.write(f"{name} = {grab(name, text)!r}\n")


if __name__ == "__main__":
    main()
