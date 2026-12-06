#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import itertools
import json
import subprocess
import sys
import urllib.request
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent


def extract_digest(wasm: bytes) -> bytes:
    pos = wasm.index(b"CCVM1@")
    return wasm[pos + 9 : pos + 73]


def printable(b: bytes) -> bool:
    return all(32 <= x < 127 for x in b)


def show_candidate(label: str, b: bytes) -> None:
    if b"NHNC{" in b or printable(b.rstrip(b"\x00")):
        print(f"{label}: {b!r}")


def fetch(url: str) -> tuple[str, bytes]:
    info = json.loads(urllib.request.urlopen(url + "/api/info", timeout=10).read())
    wasm = urllib.request.urlopen(url + "/assets/manual.css;name=auth;handler=component", timeout=10).read()
    return info["team"], extract_digest(wasm)


def main() -> None:
    urls = sys.argv[1:]
    if not urls:
        urls = ["http://chal3.teagod.tech:34176"]

    rows = []
    for url in urls:
        team, digest = fetch(url.rstrip("/"))
        rows.append((url, team, digest))
        print(f"url={url} team={team} digest={digest.hex()}")

    hashers = [
        ("sha256", lambda x: hashlib.sha256(x).digest()),
        ("sha512", lambda x: hashlib.sha512(x).digest()),
        ("sha3_256", lambda x: hashlib.sha3_256(x).digest()),
        ("sha3_512", lambda x: hashlib.sha3_512(x).digest()),
        ("blake2b", lambda x: hashlib.blake2b(x).digest()),
        ("blake2s", lambda x: hashlib.blake2s(x).digest()),
    ]
    encodings = [
        ("ascii", lambda t: t.encode()),
        ("hexbytes", lambda t: bytes.fromhex(t)),
    ]
    prefixes = [b"", b"team:", b"confused:", b"component-vault:", b"auth:", b"NHNC:"]
    suffixes = [b"", b":auth", b":component", b":flag", b":NHNC"]

    for url, team, digest in rows:
        for enc_name, enc in encodings:
            seed0 = enc(team)
            for pre, suf in itertools.product(prefixes, suffixes):
                seed = pre + seed0 + suf
                for hname, hfun in hashers:
                    stream = hfun(seed)
                    if len(stream) < len(digest):
                        stream = (stream * ((len(digest) // len(stream)) + 1))[: len(digest)]
                    x = bytes(a ^ b for a, b in zip(digest, stream))
                    show_candidate(f"{url} xor {hname}({enc_name},{pre!r},{suf!r})", x)

    if len(rows) >= 2:
        print("pairwise digest XORs:")
        for (u1, t1, d1), (u2, t2, d2) in itertools.combinations(rows, 2):
            x = bytes(a ^ b for a, b in zip(d1, d2))
            show_candidate(f"{u1} xor {u2}", x)


if __name__ == "__main__":
    main()
