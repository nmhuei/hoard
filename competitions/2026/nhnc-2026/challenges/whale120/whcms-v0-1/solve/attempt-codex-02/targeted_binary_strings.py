#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


NEEDLES = [
    b"admin-note",
    b"The whale account",
    b"randomBytes",
    b"signer_secret",
    b"SIGNER_SECRET_PATH",
    b"createHash",
    b"password_hash",
    b"INSERT INTO users",
    b"INSERT INTO posts",
    b"SELECT id, username, role, password_hash",
    b"sid",
    b"issueSession",
    b"requireLogin",
    b"Set-Cookie",
    b"crypto",
    b"whale",
    b"reader",
    b"member",
    b"admin",
]

ASCII = re.compile(rb"[ -~]{4,}")


def printable(data):
    return "".join(chr(b) if b in b"\r\n\t" or 32 <= b <= 126 else "." for b in data)


def scan(path: Path):
    data = path.read_bytes()
    low = data.lower()
    hits = []
    for needle in NEEDLES:
        start = 0
        nlow = needle.lower()
        count = 0
        while True:
            off = low.find(nlow, start)
            if off < 0 or count >= 20:
                break
            window = data[max(0, off - 700) : min(len(data), off + 1200)]
            strings = [m.group(0).decode("latin1", "replace") for m in ASCII.finditer(window)]
            hits.append(
                {
                    "needle": needle.decode("latin1"),
                    "offset": off,
                    "context": printable(data[max(0, off - 220) : min(len(data), off + 360)]),
                    "near_strings": strings[:80],
                }
            )
            start = off + 1
            count += 1
    return {"path": str(path), "size": len(data), "hits": hits}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default="work/handout-extract/dist")
    ap.add_argument("--out", default="targeted_binary_strings.json")
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    dist = root / args.dist
    files = [dist / "bin" / name for name in ["whcms-init", "whcms-web", "whcms-signer"]]
    results = [scan(p) for p in files]
    (root / args.out).write_text(json.dumps(results, indent=2, sort_keys=True))
    for res in results:
        print("##", res["path"], "hits", len(res["hits"]))
        for hit in res["hits"][:60]:
            print(f"- {hit['needle']} @ {hit['offset']}: {hit['context'][:260]}")


if __name__ == "__main__":
    main()
