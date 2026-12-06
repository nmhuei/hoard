#!/usr/bin/env python3
import base64
import codecs
import pathlib
import re
import zlib

body = pathlib.Path("work/pyhttp/http-39-0-HTTP_1.1_200_OK.body").read_bytes()
outdir = pathlib.Path("work/suspicious")
outdir.mkdir(parents=True, exist_ok=True)

candidates = []
for name, fn in [
    ("zlib", lambda b: zlib.decompress(b)),
    ("raw-deflate", lambda b: zlib.decompress(b, -15)),
    ("gzip", lambda b: zlib.decompress(b, 16 + zlib.MAX_WBITS)),
]:
    try:
        decoded = fn(body)
        (outdir / f"{name}.bin").write_bytes(decoded)
        candidates.append((name, decoded))
    except Exception as e:
        candidates.append((name + "-error", str(e).encode()))

print("raw_len", len(body), "raw_hex", body.hex())
for name, data in candidates:
    print(f"== {name} ==")
    print(repr(data))
    text = data.decode("latin1", "replace")
    print(text)
    m = re.search(r"FLAG-[A-Za-z0-9_{}@./:+?&%#=,';()\\[\\]-]+", text)
    if m:
        print("FLAG_CANDIDATE", m.group(0))
    for transform in ("rot13", "base64"):
        try:
            if transform == "rot13":
                t = codecs.decode(text, "rot_13")
            else:
                t = base64.b64decode(re.sub(r"[^A-Za-z0-9+/=]", "", text), validate=False).decode("latin1", "replace")
            print(f"-- {transform} --")
            print(t)
        except Exception:
            pass
