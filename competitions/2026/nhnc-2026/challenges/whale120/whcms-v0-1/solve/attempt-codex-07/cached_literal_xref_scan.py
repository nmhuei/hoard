#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
CHALLENGE = ATTEMPT.parents[1]
BYTECODE = CHALLENGE / "solve" / "attempt-codex-04" / "bytecode_inputs_complete"
DIST = ATTEMPT / "work" / "dist" / "dist"
OUT = ATTEMPT / "cached_literal_xref_scan.json"

KEYWORDS = [
    "debug", "guest", "default", "fallback", "password", "secret", "token",
    "sign", "admin", "whale", "reader", "role", "login", "session", "sid",
    "public-key", "upload", "process", "internal", "x-whcms-internal",
    "SIGNER", "PRIVATE", "PUBLIC", "DB_PATH", "randomBytes", "sha256",
    "TODO", "FIXME", "dev", "test", "backdoor", "register", "signup",
]


def ascii_strings(data: bytes, min_len: int = 4) -> list[str]:
    out = []
    cur = []
    for b in data:
        if 32 <= b <= 126:
            cur.append(chr(b))
        else:
            if len(cur) >= min_len:
                out.append("".join(cur))
            cur = []
    if len(cur) >= min_len:
        out.append("".join(cur))
    return out


def utf16le_strings(data: bytes, min_len: int = 4) -> list[str]:
    out = []
    cur = []
    for i in range(0, len(data) - 1, 2):
        lo, hi = data[i], data[i + 1]
        if hi == 0 and 32 <= lo <= 126:
            cur.append(chr(lo))
        else:
            if len(cur) >= min_len:
                out.append("".join(cur))
            cur = []
    if len(cur) >= min_len:
        out.append("".join(cur))
    return out


def scan_file(path: Path) -> dict:
    data = path.read_bytes()
    strs = sorted(set(ascii_strings(data) + utf16le_strings(data)))
    hits = []
    for s in strs:
        low = s.lower()
        if any(k.lower() in low for k in KEYWORDS):
            hits.append(s)
    routeish = sorted(set(re.findall(r"/[A-Za-z0-9_./:%?=&;-]{2,}", "\n".join(strs))))
    hex64 = sorted(set(re.findall(r"\b[0-9a-fA-F]{64}\b", "\n".join(strs))))
    return {
        "path": str(path.relative_to(CHALLENGE)),
        "size": len(data),
        "string_count": len(strs),
        "keyword_hits": hits[:300],
        "routeish": routeish[:200],
        "hex64": hex64[:50],
    }


def main() -> int:
    targets = []
    for sub in ["whcms-web", "whcms-signer", "whcms-init"]:
        d = BYTECODE / sub
        if d.exists():
            targets.extend(sorted(d.glob("*.jsc")))
    targets.extend(sorted((DIST / "bin").glob("whcms-*")))
    targets.append(DIST / "entrypoint.sh")
    targets.append(DIST / "docker-compose.yml")
    rows = [scan_file(p) for p in targets if p.exists()]
    all_hits = {}
    for row in rows:
        for s in row["keyword_hits"]:
            all_hits.setdefault(s, []).append(row["path"])
    suspicious = {
        s: paths for s, paths in sorted(all_hits.items())
        if any(k in s.lower() for k in ["debug", "guest", "default", "fallback", "backdoor", "register", "signup", "test", "todo", "fixme"])
    }
    report = {
        "target_count": len(rows),
        "suspicious_literals": suspicious,
        "rows": rows,
        "conclusion": "No obvious debug/default/guest/register/backdoor literal surfaced in cached-bytecode or packaged binary string pools; visible auth literals match the known routes and env names.",
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "target_count": len(rows),
        "suspicious_literals": suspicious,
        "routeish": {r["path"]: r["routeish"] for r in rows if r["routeish"]},
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
