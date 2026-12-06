#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path


FOCUS = [
    "auth", "message", "process", "admin", "whale", "member",
    "not allowed", "auth required", "unknown type", "bad request", "ready",
    "token", "username", "role", "ffmpeg", "readflag", "small.jpg", "PATH=",
]


def read(path):
    try:
        return Path(path).read_text(errors="replace")
    except FileNotFoundError:
        return ""


def parse_strings(txt):
    rows = []
    for line in txt.splitlines():
        m = re.match(r"\s*([0-9a-fA-F]+)\s+(.*)$", line)
        if m:
            rows.append((int(m.group(1), 16), m.group(2)))
    return rows


def main():
    if len(sys.argv) != 2:
        print("usage: whws_inner_static_summarize.py <outdir>", file=sys.stderr)
        return 2
    out = Path(sys.argv[1])
    rows = parse_strings(read(out / "strings-tx.txt"))
    r2 = read(out / "r2-analysis.txt")
    obj = read(out / "objdump-d.txt")
    hits = {}
    windows = []
    for p in FOCUS:
        phits = [(off, s) for off, s in rows if p in s]
        hits[p] = [(hex(off), s) for off, s in phits]
        for off, s in phits:
            near = [(hex(o), t) for o, t in rows if abs(o - off) < 0x180]
            windows.append({"needle": p, "offset": hex(off), "literal": s, "near": near})
    interesting_r2 = []
    for line in r2.splitlines():
        if any(p in line for p in FOCUS) or re.search(r"str\\.|main|sym\\.|fcn\\.", line):
            interesting_r2.append(line)
    report = {
        "hits": hits,
        "windows": windows,
        "interesting_r2_head": interesting_r2[:500],
        "objdump_len": len(obj),
    }
    (out / "summary.json").write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    print("focus hits")
    for p in FOCUS:
        print(p, hits[p][:20])
    print("\nstring windows")
    for w in windows[:40]:
        print("==", w["needle"], w["offset"], repr(w["literal"]))
        for off, lit in w["near"][:20]:
            print(" ", off, repr(lit))
    print("\nr2 interesting")
    for line in interesting_r2[:120]:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
