#!/usr/bin/env python3
import json
import os
import re
import zlib
from pathlib import Path

try:
    import brotli
except Exception:
    brotli = None

try:
    import zstandard as zstd
except Exception:
    zstd = None

ROOTS = [
    Path.home() / "Library/Application Support/discord/Cache/Cache_Data",
    Path.home() / "Library/Application Support/Discord/Cache/Cache_Data",
]

CHANNEL = b"/api/v9/channels/1516420858539675678/messages"
TERMS = [
    "Announcement Board",
    "announcement",
    "Axolotzl",
    "spawn2pwn",
    "spawn 14",
    "tracks 14",
    "track 14",
    "10014",
    "FLAG-",
]

SECRETISH = [
    re.compile(rb"[\w-]{24}\.[\w-]{6}\.[\w-]{25,}"),
    re.compile(rb"mfa\.[\w-]{60,}"),
    re.compile(rb"(api[_-]?key|token|authorization|password|secret)[\"':= ]{1,8}[A-Za-z0-9_./+=-]{8,}", re.I),
]

def redact_bytes(b: bytes) -> str:
    for rx in SECRETISH:
        b = rx.sub(b"<REDACTED>", b)
    s = b.decode("utf-8", "replace")
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]+", " ", s)

def candidates(blob: bytes):
    yield ("raw", blob)
    # Chromium simple cache metadata often precedes a full HTTP-ish header/body.
    for marker in [b"\r\n\r\n", b"\n\n"]:
        pos = blob.find(marker)
        if pos >= 0:
            yield ("after-header", blob[pos + len(marker):])
    for start in range(0, min(len(blob), 512)):
        part = blob[start:]
        if part[:1] in (b"[", b"{"):
            yield (f"json-at-{start}", part)
        if brotli:
            try:
                yield (f"brotli-at-{start}", brotli.decompress(part))
            except Exception:
                pass
        try:
            yield (f"zlib-at-{start}", zlib.decompress(part))
        except Exception:
            pass
        try:
            yield (f"gzip-at-{start}", zlib.decompress(part, 16 + zlib.MAX_WBITS))
        except Exception:
            pass
        if zstd:
            try:
                yield (f"zstd-at-{start}", zstd.ZstdDecompressor().decompress(part))
            except Exception:
                pass

def summarize_json(text: str):
    try:
        obj = json.loads(text)
    except Exception:
        return None
    rows = []
    if isinstance(obj, list):
        for msg in obj:
            if not isinstance(msg, dict):
                continue
            author = msg.get("author") or {}
            rows.append({
                "id": msg.get("id"),
                "ts": msg.get("timestamp"),
                "author": author.get("username"),
                "content": msg.get("content"),
                "attachments": [a.get("url") for a in msg.get("attachments", []) if isinstance(a, dict)],
            })
    return rows

def main():
    files = []
    for root in ROOTS:
        if not root.exists():
            continue
        for p in root.iterdir():
            if p.is_file():
                try:
                    data = p.read_bytes()
                except OSError:
                    continue
                if CHANNEL in data:
                    files.append((p, data))
    print(f"message cache files: {len(files)}")
    decoded = 0
    relevant = []
    for path, data in files:
        for kind, out in candidates(data):
            text = redact_bytes(out)
            rows = summarize_json(text)
            if rows is not None:
                decoded += 1
                joined = json.dumps(rows, ensure_ascii=False)
                if any(t.lower() in joined.lower() for t in TERMS):
                    relevant.append((str(path), kind, rows))
                break
    print(f"decoded json responses: {decoded}")
    print(f"relevant responses: {len(relevant)}")
    for path, kind, rows in relevant[:20]:
        print(f"\n--- {path} via {kind} rows={len(rows)}")
        for row in rows:
            blob = json.dumps(row, ensure_ascii=False)
            if any(t.lower() in blob.lower() for t in TERMS):
                print(blob)

    if not relevant:
        print("No decoded message JSON contained target terms.")
        # Print a compact inventory of decoded rows around bot/user command chatter.
        shown = 0
        for path, data in files:
            for kind, out in candidates(data):
                rows = summarize_json(redact_bytes(out))
                if rows is None:
                    continue
                for row in rows:
                    content = (row.get("content") or "")
                    if "$spawn2pwn" in content or "spawn" in content.lower() or "challenge" in content.lower():
                        print(json.dumps(row, ensure_ascii=False))
                        shown += 1
                        if shown >= 80:
                            return
                break

if __name__ == "__main__":
    main()
