#!/usr/bin/env python3
import os
import re

ROOTS = [
    "/work/competitions/ringzer0/challenges",
]

TERMS = [
    re.compile(rb"Base64 As A Service", re.I),
    re.compile(rb"Pwn232", re.I),
    re.compile(rb"082af102c35fbf47600a8cccd0cdc6e1", re.I),
    re.compile(rb"challenges\.ringzer0ctf\.com.{0,40}10232", re.I),
    re.compile(rb"base64 decoder", re.I),
]

SKIP_DIRS = {b".git", b"node_modules", b"__pycache__", b"external_argilo_ringzer0"}
MAX_SIZE = 2_000_000


def interesting(path):
    try:
        st = os.stat(path)
    except OSError:
        return False
    if st.st_size > MAX_SIZE:
        return False
    return True


def scan_file(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError:
        return
    for term in TERMS:
        m = term.search(data)
        if m:
            start = max(0, m.start() - 120)
            end = min(len(data), m.end() + 180)
            snippet = data[start:end].replace(b"\n", b"\\n")
            print(f"HIT {path} term={term.pattern!r} snippet={snippet[:500]!r}")


def main():
    for root in ROOTS:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d.encode() not in SKIP_DIRS]
            for name in filenames:
                path = os.path.join(dirpath, name)
                if interesting(path):
                    scan_file(path)


if __name__ == "__main__":
    main()
