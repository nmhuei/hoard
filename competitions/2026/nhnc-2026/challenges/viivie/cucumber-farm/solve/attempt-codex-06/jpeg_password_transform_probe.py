#!/usr/bin/env python3
import base64
import datetime as dt
import json
import re
import zlib
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
CHALLENGE_DIR = ATTEMPT_DIR.parents[1]
IMAGE = CHALLENGE_DIR / "handout" / "captured-live" / "Mutsumi.ico"
FLAG_RE = re.compile(rb"NHNC\{[^}\s]{1,300}\}")
TEXT_RE = re.compile(rb"[ -~]{8,}")


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def jpeg_surfaces(data):
    surfaces = {"full": data}
    if not data.startswith(b"\xff\xd8"):
        return surfaces
    i = 2
    segment_index = 0
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            nxt = data.find(b"\xff", i)
            if nxt < 0:
                break
            i = nxt
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker == 0xD9:
            if i < len(data):
                surfaces["trailing_after_eoi"] = data[i:]
            break
        if marker == 0xDA:
            eoi = data.find(b"\xff\xd9", i)
            if eoi < 0:
                surfaces["entropy_scan"] = data[i:]
                break
            surfaces["entropy_scan"] = data[i:eoi]
            i = eoi + 2
            if i < len(data):
                surfaces["trailing_after_eoi"] = data[i:]
            break
        if i + 2 > len(data):
            break
        size = int.from_bytes(data[i:i + 2], "big")
        payload = data[i + 2:i + size]
        label = f"segment_{segment_index:02d}_ff{marker:02x}"
        surfaces[label] = payload
        segment_index += 1
        i += size
    return surfaces


def xor_repeat(data, key):
    if not key:
        return data
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def bit_extract(data, bit, msb_first=True):
    out = bytearray()
    acc = 0
    n = 0
    for b in data:
        val = (b >> bit) & 1
        if msb_first:
            acc = (acc << 1) | val
        else:
            acc |= val << n
        n += 1
        if n == 8:
            out.append(acc)
            acc = 0
            n = 0
    return bytes(out)


def scan_blob(label, blob, hits):
    flags = sorted(set(m.decode("ascii", "replace") for m in FLAG_RE.findall(blob)))
    texts = []
    for m in TEXT_RE.findall(blob):
        lower = m.lower()
        if any(tok in lower for tok in [b"nhnc", b"flag", b"cucumber", b"mutsumi", b"itsneversun", b"secret"]):
            texts.append(m[:240].decode("ascii", "replace"))
    if flags or texts:
        hits.append({"label": label, "flags": flags, "texts": texts[:20], "length": len(blob)})


def try_decompress(label, blob, hits):
    for start in range(min(len(blob), 512)):
        for wbits in (15, -15, 31):
            try:
                dec = zlib.decompress(blob[start:], wbits=wbits)
            except Exception:
                continue
            scan_blob(f"{label}:zlib@{start}:wbits{wbits}", dec, hits)


def main():
    outdir = ATTEMPT_DIR / "jpeg-password-transform-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    data = IMAGE.read_bytes()
    surfaces = jpeg_surfaces(data)
    keys = [b"itsneversun", b"ItsNeverSun", b"ITSNEVERSUN"]
    hits = []
    for name, surf in surfaces.items():
        scan_blob(name, surf, hits)
        try_decompress(name, surf, hits)
        for key in keys:
            scan_blob(f"{name}:xor:{key.decode()}", xor_repeat(surf, key), hits)
            for k in sorted(set(key)):
                scan_blob(f"{name}:xor-byte:{k:02x}", bytes(b ^ k for b in surf), hits)
        for bit in range(8):
            scan_blob(f"{name}:bit{bit}:msb", bit_extract(surf, bit, True), hits)
            scan_blob(f"{name}:bit{bit}:lsb", bit_extract(surf, bit, False), hits)
    # Some CTF authors hide text as base64-ish runs in metadata.
    for m in re.findall(rb"[A-Za-z0-9+/=_-]{16,}", data):
        for altchars in (None, b"-_"):
            try:
                dec = base64.b64decode(m + b"=" * ((4 - len(m) % 4) % 4), altchars=altchars, validate=False)
            except Exception:
                continue
            scan_blob(f"base64-run:{m[:32].decode('ascii', 'replace')}", dec, hits)
    flags = sorted({flag for hit in hits for flag in hit.get("flags", [])})
    report = {
        "image": str(IMAGE),
        "surface_lengths": {k: len(v) for k, v in surfaces.items()},
        "keys": [k.decode() for k in keys],
        "hit_count": len(hits),
        "flags": flags,
        "hits": hits[:200],
    }
    (outdir / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "outdir": str(outdir),
        "flags": flags,
        "hit_count": len(hits),
        "surface_lengths": report["surface_lengths"],
        "sample_hits": hits[:5],
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if flags else 2


if __name__ == "__main__":
    raise SystemExit(main())
