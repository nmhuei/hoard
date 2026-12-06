#!/usr/bin/env python3
import json
import re
from pathlib import Path


OUT = Path("solve/attempt-codex-03/whws_inner_static")
KEYWORDS = [
    "auth", "message", "process", "upload", "file", "media", "admin", "whale",
    "member", "not allowed", "auth required", "unknown type", "bad request",
    "ready", "ffmpeg", "username", "role", "token", "signature", "exp",
    "uploads", "WHCMS", "WS_SOCKET", "fork", "exec", "system", "popen",
]


def hits(path: Path, patterns=KEYWORDS, limit=500):
    if not path.exists():
        return []
    out = []
    for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        low = line.lower()
        if any(p.lower() in low for p in patterns):
            out.append({"line": i, "text": line[:500]})
            if len(out) >= limit:
                break
    return out


def function_lines():
    path = OUT / "r2-analysis.txt"
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(errors="replace").splitlines():
        if re.match(r"0x[0-9a-f]+\\s+\\d+\\s+\\d+\\s+", line) or " sym." in line or " main" in line:
            rows.append(line[:400])
    return rows[:300]


def main():
    summary = {
        "file": (OUT / "file.txt").read_text(errors="replace") if (OUT / "file.txt").exists() else "",
        "sha256": (OUT / "sha256.txt").read_text(errors="replace") if (OUT / "sha256.txt").exists() else "",
        "imports": hits(OUT / "rabin-imports.txt", ["exec", "system", "popen", "fork", "socket", "accept", "bind", "listen", "open", "read", "write", "dir", "json", "ssl"], 300),
        "strings": hits(OUT / "strings-tx.txt", KEYWORDS, 500),
        "rabin_strings": hits(OUT / "rabin-strings.txt", KEYWORDS, 500),
        "r2_hits": hits(OUT / "r2-analysis.txt", KEYWORDS, 500),
        "functions": function_lines(),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2)[:16000])


if __name__ == "__main__":
    main()
