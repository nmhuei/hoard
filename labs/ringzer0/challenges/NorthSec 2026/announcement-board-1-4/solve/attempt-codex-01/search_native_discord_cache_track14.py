#!/usr/bin/env python3
import os
import re
from pathlib import Path

HOME = Path.home()
ROOTS = [
    HOME / "Library/Application Support/discord",
    HOME / "Library/Application Support/Discord",
    HOME / "Library/Application Support/discordcanary",
    HOME / "Library/Application Support/DiscordCanary",
    HOME / "Library/Application Support/discordptb",
    HOME / "Library/Application Support/DiscordPTB",
]

TERMS = [
    "Announcement Board",
    "announcement",
    "Axolotzl",
    "spawn2pwn",
    "spawn 14",
    "tracks 14",
    "track 14",
    "10014",
    "420",
    "northsec-challenges",
]

SECRETISH = [
    re.compile(rb"[\w-]{24}\.[\w-]{6}\.[\w-]{25,}"),
    re.compile(rb"mfa\.[\w-]{60,}"),
    re.compile(rb"(api[_-]?key|token|authorization|password|secret)[\"':= ]{1,8}[A-Za-z0-9_./+=-]{8,}", re.I),
]

def redact(blob: bytes) -> str:
    out = blob
    for rx in SECRETISH:
        out = rx.sub(b"<REDACTED>", out)
    text = out.decode("utf-8", "replace")
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

def iter_files(root: Path):
    if not root.exists():
        return
    for dirpath, dirnames, filenames in os.walk(root):
        # Avoid massive media/code-cache blobs unless term-containing names lead us there.
        rel = Path(dirpath).relative_to(root)
        parts = {p.lower() for p in rel.parts}
        if {"gpucache", "code cache", "shadercache"}.intersection(parts):
            dirnames[:] = []
            continue
        for name in filenames:
            p = Path(dirpath) / name
            try:
                if p.stat().st_size > 25_000_000:
                    continue
            except OSError:
                continue
            yield p

def main():
    roots = [r for r in ROOTS if r.exists()]
    print("roots:")
    for r in roots:
        print(f"- {r}")
    if not roots:
        print("no native Discord app support directory found")
        return

    needles = [(t, t.lower().encode()) for t in TERMS]
    hits = []
    for root in roots:
        for path in iter_files(root):
            try:
                data = path.read_bytes()
            except OSError:
                continue
            low = data.lower()
            found = [term for term, needle in needles if needle in low]
            if not found:
                continue
            for term in found:
                idx = low.find(term.lower().encode())
                start = max(0, idx - 260)
                end = min(len(data), idx + 420)
                hits.append((str(path), term, redact(data[start:end])))

    print(f"hits: {len(hits)}")
    for i, (path, term, context) in enumerate(hits[:200], 1):
        print(f"\n--- hit {i}: term={term!r} file={path}")
        print(context[:1200])

if __name__ == "__main__":
    main()
