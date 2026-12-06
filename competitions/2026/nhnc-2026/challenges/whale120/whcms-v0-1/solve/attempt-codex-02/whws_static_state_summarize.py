#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path


def read(path):
    try:
        return Path(path).read_text(errors="replace")
    except FileNotFoundError:
        return ""


def parse_string_offsets(text):
    rows = []
    for line in text.splitlines():
        m = re.match(r"\s*([0-9a-fA-F]+)\s+(.*)$", line)
        if m:
            rows.append((int(m.group(1), 16), m.group(2)))
    return rows


def main():
    if len(sys.argv) != 2:
        print("usage: whws_static_state_summarize.py <outdir>", file=sys.stderr)
        return 2
    out = Path(sys.argv[1])
    strings_txt = read(out / "strings-tx.txt")
    windows = read(out / "string-windows.txt")
    r2_xrefs = read(out / "r2-string-xrefs.txt")
    rabin = read(out / "rabin2-zz.txt")
    rows = parse_string_offsets(strings_txt)
    focus = ["not allowed", "auth required", "unknown type", "bad request", "process", "message", "auth", "ready", "member", "admin", "whale", "ffmpeg"]
    hits = {p: [(hex(o), s) for o, s in rows if p in s] for p in focus}
    clusters = []
    for p in focus:
        for off, s in [(o, s) for o, s in rows if p in s]:
            near = [(hex(o), t) for o, t in rows if abs(o - off) <= 0x200]
            clusters.append({"needle": p, "offset": hex(off), "literal": s, "near": near[:80]})
    report = {
        "hits": hits,
        "cluster_count": len(clusters),
        "clusters": clusters,
        "has_r2_xrefs": bool(r2_xrefs.strip()) and "missing" not in r2_xrefs[:200].lower(),
        "r2_xrefs_head": r2_xrefs[:6000],
        "rabin_head": rabin[:6000],
        "windows_head": windows[:6000],
    }
    (out / "state-summary.json").write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    print("focus hits")
    for p in focus:
        print(p, hits[p][:10])
    print("\nclusters")
    for c in clusters[:20]:
        print("==", c["needle"], c["offset"], repr(c["literal"]))
        for off, lit in c["near"][:20]:
            print(" ", off, repr(lit))
    if r2_xrefs.strip():
        print("\nr2 xrefs head")
        print(r2_xrefs[:2000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
