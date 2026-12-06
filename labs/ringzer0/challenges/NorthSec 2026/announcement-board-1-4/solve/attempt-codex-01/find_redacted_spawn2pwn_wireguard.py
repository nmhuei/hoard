#!/usr/bin/env python3
import os
import re
from pathlib import Path

ROOTS = [
    Path.home() / ".config",
    Path.home() / "Library" / "Application Support",
    Path.home() / "Downloads",
    Path("/usr/local/etc"),
    Path("/opt/homebrew/etc"),
    Path("/etc"),
]

NAME_RE = re.compile(r"(spawn2pwn|s2p|ringzer0|wireguard|wg|northsec)", re.I)
LINE_RE = re.compile(r"(Address|AllowedIPs|Endpoint|DNS|PersistentKeepalive|Name|Table)\s*=", re.I)
SECRET_RE = re.compile(r"(PrivateKey|PresharedKey|PublicKey)\s*=\s*\S+", re.I)


def safe_line(line: str) -> str:
    line = SECRET_RE.sub(lambda m: m.group(1).split("=")[0] + "=<redacted-key>", line)
    return line.rstrip()[:240]


def main() -> None:
    seen = 0
    for root in ROOTS:
        if not root.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            # Avoid enormous app caches; we only want config-like files.
            parts = set(Path(dirpath).parts)
            if {"Caches"} & parts or {"Cache"} & parts:
                dirnames[:] = []
                continue
            for fn in filenames:
                path = Path(dirpath) / fn
                if not (NAME_RE.search(str(path)) or path.suffix.lower() in {".conf", ".ini", ".toml", ".yml", ".yaml"}):
                    continue
                try:
                    if path.stat().st_size > 200_000:
                        continue
                    text = path.read_text("utf-8", "replace")
                except Exception:
                    continue
                if not NAME_RE.search(str(path) + "\n" + text):
                    continue
                interesting = []
                for line in text.splitlines():
                    if LINE_RE.search(line) or NAME_RE.search(line):
                        interesting.append(safe_line(line))
                if interesting:
                    seen += 1
                    print(f"=== {path}")
                    for line in interesting[:80]:
                        print(line)
    print(f"TOTAL_MATCHING_FILES={seen}")


if __name__ == "__main__":
    main()
