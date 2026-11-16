#!/usr/bin/env python3
"""Locate possible CTF flag prefixes in an image without loading it into RAM."""

from pathlib import Path
import sys


PATTERNS = {
    "ascii": b"flag{",
    "ascii-upper": b"FLAG{",
    "utf16le": "flag{".encode("utf-16le"),
    "utf16le-upper": "FLAG{".encode("utf-16le"),
}
CHUNK = 16 * 1024 * 1024


def main(image: Path) -> None:
    overlap = max(map(len, PATTERNS.values())) - 1
    offset = 0
    tail = b""
    with image.open("rb") as fh:
        while data := fh.read(CHUNK):
            block = tail + data
            base = offset - len(tail)
            for name, marker in PATTERNS.items():
                start = 0
                while (found := block.lower().find(marker.lower(), start)) != -1:
                    absolute = base + found
                    context = block[found : found + 160]
                    print(f"{name}\t{absolute}\t{context.hex()}")
                    start = found + 1
            tail = block[-overlap:]
            offset += len(data)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"usage: {sys.argv[0]} IMAGE")
    main(Path(sys.argv[1]))
