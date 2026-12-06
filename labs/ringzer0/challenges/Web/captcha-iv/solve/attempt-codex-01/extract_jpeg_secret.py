#!/usr/bin/env python3
from pathlib import Path
import json
import sys


def jpeg_comments(data):
    comments = []
    i = 0
    if not data.startswith(b"\xff\xd8"):
        return comments
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xD9, 0xDA):
            break
        if i + 2 > len(data):
            break
        length = int.from_bytes(data[i:i + 2], "big")
        segment = data[i + 2:i + length]
        if marker == 0xFE:
            comments.append(segment.decode("latin-1", errors="replace"))
        i += length
    return comments


def main():
    path = Path(sys.argv[1])
    comments = jpeg_comments(path.read_bytes())
    secrets = []
    for c in comments:
        if c.startswith("SECRET:"):
            secrets.append(c.split(":", 1)[1].strip())
    print(json.dumps({"path": str(path), "comments": comments, "secrets": secrets}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
