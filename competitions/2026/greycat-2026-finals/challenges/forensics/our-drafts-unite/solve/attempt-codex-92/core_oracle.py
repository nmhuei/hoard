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
}
FLAG_RE = re.compile(rb"grey\{[^}\r\n]{1,200}\}", re.I)


def check(buf: bytes):
    magic = next((label for sig, label in MAGICS.items() if buf.startswith(sig)), "")
    flags = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(buf)]
    return magic, flags


def decrypts(ct: bytes, key: bytes, n: int):
    p = ct[:n]
    for k in key_sizes(key):
        bits = len(k) * 8
        usable = p[: len(p) - (len(p) % 16)]
        if usable:
            yield f"aes-{bits}-ecb", AES.new(k, AES.MODE_ECB).decrypt(usable)
        ivs = [("zero", b"\0" * 16), ("ct0", ct[:16].ljust(16, b"\0")), ("shaiv", hashlib.sha256(key + b"iv").digest()[:16])]
        for ivn, iv in ivs:
            if usable:
                yield f"aes-{bits}-cbc:{ivn}", AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)
            yield f"aes-{bits}-ctr:{ivn}", AES.new(k, AES.MODE_CTR, counter=Counter.new(128, initial_value=int.from_bytes(iv, "big"))).decrypt(p)
            yield f"aes-{bits}-gcm:{ivn}", AES.new(k, AES.MODE_GCM, nonce=iv[:12]).decrypt(p)
    h = hashlib.sha256(key).digest()
    for nn, nonce in [("zero8", b"\0" * 8), ("ct0_8", ct[:8].ljust(8, b"\0")), ("sha8", hashlib.sha256(key + b"nonce").digest()[:8])]:
        yield f"chacha20:{nn}", ChaCha20.new(key=h, nonce=nonce).decrypt(p)
        yield f"salsa20:{nn}", Salsa20.new(key=h, nonce=nonce).decrypt(p)
    yield "rc4", ARC4.new(key).decrypt(p)


def main() -> int:
    inputs = Path("inputs")
    out = Path("outputs/core_oracle")
    out.mkdir(parents=True, exist_ok=True)
    love_path = inputs / "a_life_to_love.png"
    paint_path = inputs / "a_life_to_paint.png"
    kid_path = inputs / "modified_67_kid.png"
    love, paint, kid = read_rgb(love_path), read_rgb(paint_path), read_rgb(kid_path)
    all_cts = build_ciphertexts(love, paint, kid)
    keep_names = {
        "draft1_rgb_raw", "draft1_rgb_planar", "draft1_r_raw", "draft1_g_raw", "draft1_b_raw",
        "resid_mod8_rgb_symbols_3bit_big", "resid_mod8_rgb_symbols_3bit_little",
        "xor_low3_rgb_symbols_3bit_big", "xor_low3_rgb_symbols_3bit_little",
        "draft1_xor_paint_crop_rgb", "draft1_xor_kid_crop_rgb", "draft1_xor_resid_tiled",
    }
    cts = [ct for ct in all_cts if ct.name in keep_names]
    keys_all = build_keys(paint_path, love_path, paint, love)
    keys = [k for k in keys_all if (
        k.name in {
            "paint_file:sha256", "paint_file:sha1", "paint_file:md5", "paint_file:blake2s",
            "paint_pixels:sha256", "paint_pixels:sha1", "paint_pixels:md5", "paint_pixels:blake2s",
            "love_file_reverse_key:sha256", "love_pixels_reverse_key:sha256",
        }
        or k.name.endswith(":raw")
        or k.name.endswith(":sha256")
        or k.name.endswith(":pbkdf2:empty")
        or k.name.endswith(":scrypt:empty")
        or ":direct_off0_len" in k.name
        or ":direct_off8_len" in k.name
        or ":direct_off16_len" in k.name
    )]
    rows = []
    tested = 0
    for ct in cts:
        for off in (0, 8, 12, 16, 32, 67):
            data = ct.data[off:] if off else ct.data
            view = f"{ct.name}:skip{off}" if off else ct.name
            for key in keys:
                for method, pt in decrypts(data, key.data, 65536):
                    tested += 1
                    magic, flags = check(pt)
                    if magic or flags:
                        rows.append({"ct": view, "key": key.name, "method": method, "magic": magic, "flags": "|".join(flags), "head_hex": pt[:64].hex()})
    with (out / "core_hits.csv").open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=["ct", "key", "method", "magic", "flags", "head_hex"])
        wr.writeheader()
        wr.writerows(rows)
    summary = {"ciphertexts": [c.name for c in cts], "key_count": len(keys), "tested": tested, "hits": len(rows), "rows": rows}
    (out / "core_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2)[:12000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
