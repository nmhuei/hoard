#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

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


def views(ct):
    yield ct.name, ct.data
    for off in (8, 12, 16, 24, 32, 33, 67, 960, 1024):
        if len(ct.data) > off + 64:
            yield f"{ct.name}:skip{off}", ct.data[off:]


def decrypts(ct: bytes, key: bytes, n: int):
    prefix = ct[:n]
    for k in key_sizes(key):
        bits = len(k) * 8
        usable = prefix[: len(prefix) - (len(prefix) % 16)]
        if usable:
            yield f"aes-{bits}-ecb", AES.new(k, AES.MODE_ECB).decrypt(usable)
        for iv_name, iv in [
            ("zero", b"\0" * 16),
            ("ct0", ct[:16].ljust(16, b"\0")),
            ("shaiv", hashlib.sha256(key + b"iv").digest()[:16]),
        ]:
            if usable:
                yield f"aes-{bits}-cbc:{iv_name}", AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)
            yield f"aes-{bits}-ctr:{iv_name}", AES.new(k, AES.MODE_CTR, counter=Counter.new(128, initial_value=int.from_bytes(iv, "big"))).decrypt(prefix)
            yield f"aes-{bits}-gcm:{iv_name}", AES.new(k, AES.MODE_GCM, nonce=iv[:12]).decrypt(prefix)
    key32 = hashlib.sha256(key).digest()
    for nonce_name, nonce in [("zero8", b"\0" * 8), ("ct0_8", ct[:8].ljust(8, b"\0")), ("sha8", hashlib.sha256(key + b"nonce").digest()[:8])]:
        yield f"chacha20:{nonce_name}", ChaCha20.new(key=key32, nonce=nonce).decrypt(prefix)
        yield f"salsa20:{nonce_name}", Salsa20.new(key=key32, nonce=nonce).decrypt(prefix)
    yield "rc4", ARC4.new(key).decrypt(prefix)
    yield "repeating_xor_external_key", bytes(b ^ key[i % len(key)] for i, b in enumerate(prefix))


def main() -> int:
    inputs = Path("inputs")
    out = Path("outputs/strict_fast")
    out.mkdir(parents=True, exist_ok=True)
    love_path = inputs / "a_life_to_love.png"
    paint_path = inputs / "a_life_to_paint.png"
    kid_path = inputs / "modified_67_kid.png"
    love, paint, kid = read_rgb(love_path), read_rgb(paint_path), read_rgb(kid_path)
    cts = build_ciphertexts(love, paint, kid)
    # Reverse-direction regions.
    for arr_name, arr in [("paint_crop_as_ct", paint[:256, :1024, :]), ("kid_crop_as_ct", kid[:256, :1024, :])]:
        cts.append(type(cts[0])(arr_name, arr.tobytes()))
    keys = build_keys(paint_path, love_path, paint, love)

    rows = []
    tested_header = 0
    for ct in cts:
        for view_name, view_data in views(ct):
            for km in keys:
                for method, pt in decrypts(view_data, km.data, 512):
                    tested_header += 1
                    magic = exact_magic(pt)
                    flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(pt)]
                    if magic or flags:
                        rows.append({"phase": "header512", "ct": view_name, "key": km.name, "method": method, "magic": magic, "flags": "|".join(flags), "head_hex": pt[:64].hex()})

    selected_cts = [ct for ct in cts if ct.name in {
        "draft1_rgb_raw", "draft1_rgb_planar", "draft1_xor_paint_crop_rgb", "draft1_xor_kid_crop_rgb",
        "resid_mod8_rgb_symbols_3bit_big", "resid_mod8_rgb_symbols_3bit_little",
        "xor_low3_rgb_symbols_3bit_big", "xor_low3_rgb_symbols_3bit_little",
    }]
    selected_keys = [k for k in keys if (
        k.name.startswith("paint_file:sha") or k.name.startswith("paint_pixels:sha") or
        k.name.startswith("paint_file:md5") or k.name.startswith("paint_pixels:md5") or
        k.name.startswith("phrase:") and (":sha256" in k.name or ":raw" in k.name or ":pbkdf2:empty" in k.name or ":scrypt:empty" in k.name)
    )]
    tested_flag = 0
    for ct in selected_cts:
        for view_name, view_data in views(ct):
            if ":skip" in view_name and not view_name.endswith(("skip8", "skip12", "skip16", "skip32")):
                continue
            for km in selected_keys:
                for method, pt in decrypts(view_data, km.data, 65536):
                    tested_flag += 1
                    flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(pt)]
                    if flags:
                        rows.append({"phase": "flag64k", "ct": view_name, "key": km.name, "method": method, "magic": "", "flags": "|".join(flags), "head_hex": pt[:64].hex()})

    with (out / "strict_fast_hits.csv").open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=["phase", "ct", "key", "method", "magic", "flags", "head_hex"])
        wr.writeheader()
        wr.writerows(rows)
    summary = {"tested_header": tested_header, "tested_flag": tested_flag, "hits": len(rows), "rows": rows}
    (out / "strict_fast_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2)[:12000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
