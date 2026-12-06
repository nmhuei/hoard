#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "pkg_binary_overlay_audit"
BIN_DIR = ATTEMPT / "handout_peek.tCNkO9" / "dist" / "bin"

TERMS = [
    b"NHNC{",
    b"/flag",
    b"flag.txt",
    b"readflag",
    b"child_process",
    b"execSync",
    b"execFile",
    b"spawn",
    b"system",
    b"debug",
    b"/debug",
    b"backdoor",
    b"secret",
    b"SIGNER_SECRET",
    b"PRIVATE_KEY",
    b"PUBLIC_KEY",
    b"WS_SOCKET_PATH",
    b"/run/whcms",
    b"/snapshot/chal",
    b"PKG_",
    b"NODE_OPTIONS",
]


def run(cmd: list[str], out: Path, timeout: int = 60) -> dict:
    try:
        cp = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        text = cp.stdout
        out.write_text(text, errors="replace")
        return {"returncode": cp.returncode, "bytes": len(text), "tail": text[-1200:]}
    except Exception as exc:
        out.write_text(repr(exc) + "\n")
        return {"error": repr(exc)}


def printable_context(data: bytes, off: int, width: int = 180) -> str:
    lo = max(0, off - width)
    hi = min(len(data), off + width)
    chunk = data[lo:hi]
    return "".join(chr(b) if 32 <= b <= 126 or b in (9, 10, 13) else "." for b in chunk)


def all_offsets(haystack: bytes, needle: bytes, limit: int = 80) -> list[int]:
    out = []
    low_h = haystack.lower()
    low_n = needle.lower()
    pos = 0
    while len(out) < limit:
        idx = low_h.find(low_n, pos)
        if idx < 0:
            break
        out.append(idx)
        pos = idx + max(1, len(needle))
    return out


def suspicious_strings(data: bytes, limit: int = 220) -> list[dict]:
    pattern = re.compile(rb"[\x20-\x7e]{5,}")
    rows = []
    term_lows = [t.lower() for t in TERMS if t not in (b"debug", b"system", b"secret")]
    for m in pattern.finditer(data):
        s = m.group(0)
        low = s.lower()
        if any(t in low for t in term_lows):
            rows.append({"offset": m.start(), "string": s[:500].decode("latin1", "replace")})
            if len(rows) >= limit:
                break
    return rows


def audit_binary(path: Path) -> dict:
    data = path.read_bytes()
    h = hashlib.sha256(data).hexdigest()
    bin_out = OUT / path.name
    bin_out.mkdir(parents=True, exist_ok=True)
    tool_outputs = {
        "file": run(["file", str(path)], bin_out / "file.txt", timeout=20),
        "readelf_sections": run(["readelf", "-SW", str(path)], bin_out / "readelf_sections.txt", timeout=60),
        "readelf_programs": run(["readelf", "-lW", str(path)], bin_out / "readelf_programs.txt", timeout=60),
        "rabin2_info": run(["rabin2", "-I", str(path)], bin_out / "rabin2_info.txt", timeout=60),
        "rabin2_sections": run(["rabin2", "-S", str(path)], bin_out / "rabin2_sections.txt", timeout=60),
    }
    term_hits = {}
    for term in TERMS:
        offs = all_offsets(data, term)
        term_hits[term.decode("latin1", "replace")] = {
            "count_limited": len(offs),
            "first_offsets": [hex(x) for x in offs[:12]],
            "contexts": [printable_context(data, x) for x in offs[:5]],
        }
    snapshot_offsets = all_offsets(data, b"/snapshot/chal", limit=400)
    pkg_offsets = all_offsets(data, b"pkg", limit=200)
    suspicious = suspicious_strings(data)
    (bin_out / "suspicious_strings.json").write_text(json.dumps(suspicious, indent=2) + "\n")
    return {
        "name": path.name,
        "size": len(data),
        "sha256": h,
        "tool_outputs": tool_outputs,
        "snapshot_offsets_sample": [hex(x) for x in snapshot_offsets[:30]],
        "snapshot_offsets_count_limited": len(snapshot_offsets),
        "pkg_offsets_sample": [hex(x) for x in pkg_offsets[:30]],
        "pkg_offsets_count_limited": len(pkg_offsets),
        "term_hits": term_hits,
        "suspicious_strings_sample": suspicious[:80],
    }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    if not BIN_DIR.exists():
        raise SystemExit(f"missing existing handout copy: {BIN_DIR}")
    bins = [p for p in sorted(BIN_DIR.iterdir()) if p.is_file() and os.access(p, os.R_OK)]
    report = {"bin_dir": str(BIN_DIR), "binaries": []}
    for path in bins:
        report["binaries"].append(audit_binary(path))
    summary = {
        "bin_dir": str(BIN_DIR),
        "binaries": [
            {
                "name": b["name"],
                "size": b["size"],
                "sha256": b["sha256"],
                "snapshot_offsets_count_limited": b["snapshot_offsets_count_limited"],
                "term_counts": {
                    term: rec["count_limited"]
                    for term, rec in b["term_hits"].items()
                    if rec["count_limited"]
                },
                "high_signal_contexts": {
                    term: rec["contexts"][:3]
                    for term, rec in b["term_hits"].items()
                    if rec["count_limited"] and term.lower() in {"nhnc{", "/flag", "flag.txt", "readflag", "child_process", "execsync", "execfile", "spawn", "/debug", "backdoor"}
                },
                "suspicious_strings_sample": b["suspicious_strings_sample"][:20],
            }
            for b in report["binaries"]
        ],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
