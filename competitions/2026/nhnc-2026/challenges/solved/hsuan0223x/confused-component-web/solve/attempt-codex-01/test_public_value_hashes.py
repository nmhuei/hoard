#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import itertools
import json
import urllib.request
from pathlib import Path

url = "http://chal3.teagod.tech:34199"
info = json.loads(urllib.request.urlopen(url + "/api/info", timeout=10).read())
wasm = Path("solve/attempt-codex-01/current_instance/auth_34199.wasm").read_bytes()
p = wasm.index(b"CCVM1@")
digest = wasm[p + 9 : p + 73]

values = [
    info["team"],
    str(info["server_time"]),
    url,
    "34199",
    "chal3.teagod.tech:34199",
    info["team"] + str(info["server_time"]),
    str(info["server_time"]) + info["team"],
]
hashers = [
    hashlib.md5,
    hashlib.sha1,
    hashlib.sha224,
    hashlib.sha256,
    hashlib.sha384,
    hashlib.sha512,
    hashlib.sha3_256,
    hashlib.sha3_512,
    hashlib.blake2s,
    hashlib.blake2b,
]

print("info", info)
print("digest", digest.hex())
for v in values:
    raw_variants = [v.encode()]
    if all(c in "0123456789abcdef" for c in v.lower()) and len(v) % 2 == 0:
        raw_variants.append(bytes.fromhex(v))
    for raw in raw_variants:
        for h in hashers:
            d = h(raw).digest()
            if digest == d or digest.startswith(d) or d.startswith(digest):
                print("hash match", h().name, v, raw.hex())
            stream = (d * ((len(digest) // len(d)) + 1))[: len(digest)]
            x = bytes(a ^ b for a, b in zip(digest, stream))
            if b"NHNC{" in x or all(32 <= c < 127 for c in x.rstrip(b"\0")):
                print("xor printable", h().name, v, x)
