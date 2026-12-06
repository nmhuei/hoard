#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path


ATT = Path(__file__).resolve().parent
OUT = ATT / "response_artifact_scan.log"
SKIP_DIRS = {"asan-build", "__pycache__"}
SKIP_SUFFIXES = {".py", ".cpp", ".sh", ".md", ".json"}
FLAG_RE = re.compile(rb"(?:R3CTF|r3ctf)\{[^}\r\n]{1,200}\}")
ANOM_RE = re.compile(rb"(?:Traceback|AddressSanitizer|runtime error:|Internal Server Error|ValueError|Fatal error)", re.I)


def iter_files():
    for p in ATT.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix in SKIP_SUFFIXES:
            continue
        if p.name in {"session.log", "prompt.txt", "continuation.txt"}:
            continue
        yield p


def main() -> int:
    lines: list[str] = []
    flag_hits = 0
    anomaly_hits = 0
    for p in sorted(iter_files()):
        data = p.read_bytes()
        flags = FLAG_RE.findall(data)
        anomalies = ANOM_RE.findall(data)
        if flags:
            flag_hits += len(flags)
            lines.append(f"FLAG {p.relative_to(ATT)} {flags!r}")
        if anomalies:
            anomaly_hits += len(anomalies)
            first = data.split(b"\r\n\r\n", 1)[-1][:300].decode("latin1", "replace").replace("\n", "\\n")
            lines.append(f"ANOM {p.relative_to(ATT)} markers={[a.decode('latin1','replace') for a in anomalies[:5]]} body={first!r}")
    if not lines:
        lines.append("no true flag-shaped strings or anomaly markers in response/log artifacts")
    lines.append(f"summary flag_hits={flag_hits} anomaly_hits={anomaly_hits}")
    OUT.write_text("\n".join(lines) + "\n")
    print(OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
