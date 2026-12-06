#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

import numpy as np

from Crypto.Cipher import AES, ARC4, ChaCha20, Salsa20
from Crypto.Util import Counter

from decrypt_sweep import build_ciphertexts, build_keys, key_sizes, read_rgb

MAGICS = {
    b"\x89PNG\r\n\x1a\n": "png",
    b"PK\x03\x04": "zip",
    b"BZh": "bzip2",
    b"\x1f\x8b": "gzip",
    b"%PDF": "pdf",
    b"RIFF": "riff",
    b"7z\xbc\xaf\x27\x1c": "7z",
    b"\xfd7zXZ\x00": "xz",
}
FLAG_RE = re.compile(rb"grey\{[^}\r\n]{1,200}\}", re.I)


def exact_magic(buf: bytes) -> str:
    for sig, label in MAGICS.items():
        if buf.startswith(sig):
            return label
    return ""


def add_shifted_views(cts):
    out = []
    for ct in cts:
        out.append(ct)
        for off in (8, 12, 16, 24, 32, 33, 67, 960, 1024):
            if len(ct.data) > off + 64:
                out.append(type(ct)(f"{ct.name}:skip{off}", ct.data[off:]))
    return out


def aes_prefixes(ct: bytes, key: bytes):
    n = min(len(ct), 65536)
    prefix = ct[:n]
    for k in key_sizes(key):
        bits = len(k) * 8
        usable = prefix[: n - (n % 16)]
        if usable:
            yield f"aes-{bits}-ecb", AES.new(k, AES.MODE_ECB).decrypt(usable)
        ivs = [
            ("zero", b"\0" * 16),
            ("ct0", ct[:16].ljust(16, b"\0")),
            ("sha_key_iv", hashlib.sha256(key + b"iv").digest()[:16]),
            ("sha_key_nonce", hashlib.sha256(key + b"nonce").digest()[:16]),
        ]
        for iv_name, iv in ivs:
            if usable:
                yield f"aes-{bits}-cbc:{iv_name}", AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)
            ctr = Counter.new(128, initial_value=int.from_bytes(iv, "big"))
            yield f"aes-{bits}-ctr:{iv_name}", AES.new(k, AES.MODE_CTR, counter=ctr).decrypt(prefix)
            yield f"aes-{bits}-ofb:{iv_name}", AES.new(k, AES.MODE_OFB, iv=iv).decrypt(prefix)
            yield f"aes-{bits}-cfb:{iv_name}", AES.new(k, AES.MODE_CFB, iv=iv, segment_size=128).decrypt(prefix)
        for nonce_name, nonce in [
            ("zero12", b"\0" * 12),
            ("ct0_12", ct[:12].ljust(12, b"\0")),
            ("sha12", hashlib.sha256(key + b"gcm").digest()[:12]),
        ]:
            yield f"aes-{bits}-gcm:{nonce_name}", AES.new(k, AES.MODE_GCM, nonce=nonce).decrypt(prefix)


def stream_prefixes(ct: bytes, key: bytes):
    prefix = ct[: min(len(ct), 65536)]
    key32 = hashlib.sha256(key).digest()
    for nonce_name, nonce in [
        ("zero8", b"\0" * 8),
        ("ct0_8", ct[:8].ljust(8, b"\0")),
        ("sha8", hashlib.sha256(key + b"nonce").digest()[:8]),
    ]:
        yield f"chacha20:{nonce_name}", ChaCha20.new(key=key32, nonce=nonce).decrypt(prefix)
        yield f"salsa20:{nonce_name}", Salsa20.new(key=key32[:32], nonce=nonce).decrypt(prefix)
    yield "rc4", ARC4.new(key).decrypt(prefix)


def xor_prefix(ct: bytes, key: bytes):
    prefix = ct[: min(len(ct), 65536)]
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(prefix))


def main() -> int:
    base = Path(".")
    inputs = base / "inputs"
    outputs = base / "outputs" / "strict"
    outputs.mkdir(parents=True, exist_ok=True)
    love_path = inputs / "a_life_to_love.png"
    paint_path = inputs / "a_life_to_paint.png"
    kid_path = inputs / "modified_67_kid.png"
    love, paint, kid = read_rgb(love_path), read_rgb(paint_path), read_rgb(kid_path)
    cts = build_ciphertexts(love, paint, kid)

    # Reverse-direction ciphertext candidates: draft2 regions with draft1-derived keys.
    for arr_name, arr in [("paint_crop_as_ct", paint[:256, :1024, :]), ("kid_crop_as_ct", kid[:256, :1024, :])]:
        cts.append(type(cts[0])(arr_name, arr.astype(np.uint8).tobytes()))
        for ch_i, ch in enumerate("rgb"):
            cts.append(type(cts[0])(f"{arr_name}_{ch}", arr[:, :, ch_i].astype(np.uint8).tobytes()))
    cts = add_shifted_views(cts)
    keys = build_keys(paint_path, love_path, paint, love)

    rows = []
    tested = 0
    for ct in cts:
        for km in keys:
            for method, pt in aes_prefixes(ct.data, km.data):
                tested += 1
                magic = exact_magic(pt)
                flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(pt)]
                if magic or flags:
                    rows.append({"ct": ct.name, "ct_len": len(ct.data), "key": km.name, "method": method, "magic": magic, "flags": "|".join(flags), "head_hex": pt[:64].hex()})
            for method, pt in stream_prefixes(ct.data, km.data):
                tested += 1
                magic = exact_magic(pt)
                flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(pt)]
                if magic or flags:
                    rows.append({"ct": ct.name, "ct_len": len(ct.data), "key": km.name, "method": method, "magic": magic, "flags": "|".join(flags), "head_hex": pt[:64].hex()})
            pt = xor_prefix(ct.data, km.data)
            tested += 1
            magic = exact_magic(pt)
            flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(pt)]
            if magic or flags:
                rows.append({"ct": ct.name, "ct_len": len(ct.data), "key": km.name, "method": "repeating_xor_external_key", "magic": magic, "flags": "|".join(flags), "head_hex": pt[:64].hex()})

    with (outputs / "strict_hits.csv").open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=["ct", "ct_len", "key", "method", "magic", "flags", "head_hex"])
        wr.writeheader()
        wr.writerows(rows)
    summary = {"tested_prefixes": tested, "strict_hits": len(rows), "hits": rows[:200]}
    (outputs / "strict_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2)[:12000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
