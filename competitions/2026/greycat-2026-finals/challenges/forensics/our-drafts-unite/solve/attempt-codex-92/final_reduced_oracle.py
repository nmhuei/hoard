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


def magic(buf: bytes) -> str:
    return next((label for sig, label in MAGICS.items() if buf.startswith(sig)), "")


def aes_header_decrypts(ct: bytes, key: bytes):
    p = ct[:512]
    for k in key_sizes(key):
        bits = len(k) * 8
        usable = p[: len(p) - (len(p) % 16)]
        yield f"aes-{bits}-ecb", AES.new(k, AES.MODE_ECB).decrypt(usable)
        for ivn, iv in [("zero", b"\0" * 16), ("ct0", ct[:16].ljust(16, b"\0")), ("shaiv", hashlib.sha256(key + b"iv").digest()[:16])]:
            yield f"aes-{bits}-cbc:{ivn}", AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)
            yield f"aes-{bits}-ctr:{ivn}", AES.new(k, AES.MODE_CTR, counter=Counter.new(128, initial_value=int.from_bytes(iv, "big"))).decrypt(p)
            yield f"aes-{bits}-gcm:{ivn}", AES.new(k, AES.MODE_GCM, nonce=iv[:12]).decrypt(p)


def stream_flag_decrypts(ct: bytes, key: bytes):
    p = ct[:65536]
    h = hashlib.sha256(key).digest()
    for k in key_sizes(key):
        bits = len(k) * 8
        for ivn, iv in [("zero", b"\0" * 16), ("ct0", ct[:16].ljust(16, b"\0")), ("shaiv", hashlib.sha256(key + b"iv").digest()[:16])]:
            yield f"aes-{bits}-ctr:{ivn}", AES.new(k, AES.MODE_CTR, counter=Counter.new(128, initial_value=int.from_bytes(iv, "big"))).decrypt(p)
            yield f"aes-{bits}-gcm:{ivn}", AES.new(k, AES.MODE_GCM, nonce=iv[:12]).decrypt(p)
    for nn, nonce in [("zero8", b"\0" * 8), ("ct0_8", ct[:8].ljust(8, b"\0")), ("sha8", hashlib.sha256(key + b"nonce").digest()[:8])]:
        yield f"chacha20:{nn}", ChaCha20.new(key=h, nonce=nonce).decrypt(p)
        yield f"salsa20:{nn}", Salsa20.new(key=h, nonce=nonce).decrypt(p)
    yield "rc4", ARC4.new(key).decrypt(p)


def main() -> int:
    inputs = Path("inputs")
    out = Path("outputs/final_reduced")
    out.mkdir(parents=True, exist_ok=True)
    love_path = inputs / "a_life_to_love.png"
    paint_path = inputs / "a_life_to_paint.png"
    kid_path = inputs / "modified_67_kid.png"
    love, paint, kid = read_rgb(love_path), read_rgb(paint_path), read_rgb(kid_path)
    all_cts = build_ciphertexts(love, paint, kid)
    ct_names = {
        "draft1_rgb_raw", "draft1_rgb_planar",
        "resid_mod8_rgb_symbols_3bit_big", "resid_mod8_rgb_symbols_3bit_little",
        "xor_low3_rgb_symbols_3bit_big", "xor_low3_rgb_symbols_3bit_little",
        "draft1_xor_paint_crop_rgb", "draft1_xor_kid_crop_rgb", "draft1_xor_resid_tiled",
    }
    cts = [ct for ct in all_cts if ct.name in ct_names]
    all_keys = build_keys(paint_path, love_path, paint, love)
    key_names = {
        "paint_file:sha256", "paint_file:sha1", "paint_file:md5", "paint_file:blake2s",
        "paint_pixels:sha256", "paint_pixels:sha1", "paint_pixels:md5", "paint_pixels:blake2s",
        "love_file_reverse_key:sha256", "love_pixels_reverse_key:sha256",
        "paint_file:direct_off0_len16", "paint_file:direct_off0_len24", "paint_file:direct_off0_len32",
        "paint_png_after_sig:direct_off0_len16", "paint_png_after_sig:direct_off0_len24", "paint_png_after_sig:direct_off0_len32",
        "paint_pixels:direct_off0_len16", "paint_pixels:direct_off0_len24", "paint_pixels:direct_off0_len32",
        "phrase:Verso:sha256", "phrase:Monoco:sha256", "phrase:Lumiere:sha256", "phrase:Lumière:sha256",
        "phrase:Clair Obscur:sha256", "phrase:Expedition 33:sha256",
        "phrase:a life to love:sha256", "phrase:a life to paint:sha256", "phrase:unite:sha256",
        "phrase:67:sha256", "phrase:magnum opus:sha256", "phrase:Greyhats:sha256",
    }
    keys = [k for k in all_keys if k.name in key_names]
    rows = []
    tested_header = 0
    tested_flag = 0
    for ct in cts:
        for off in (0, 8, 12, 16, 32, 67):
            if len(ct.data) <= off + 512:
                continue
            data = ct.data[off:]
            view = f"{ct.name}:skip{off}" if off else ct.name
            for key in keys:
                for method, pt in aes_header_decrypts(data, key.data):
                    tested_header += 1
                    m = magic(pt)
                    flags = [x.group(0).decode("latin1", "replace") for x in FLAG_RE.finditer(pt)]
                    if m or flags:
                        rows.append({"phase": "header512", "ct": view, "key": key.name, "method": method, "magic": m, "flags": "|".join(flags), "head_hex": pt[:64].hex()})
        # A flag-only scan on unshifted + prepended IV/nonce layouts.
        for off in (0, 8, 12, 16):
            data = ct.data[off:]
            view = f"{ct.name}:skip{off}" if off else ct.name
            for key in keys:
                for method, pt in stream_flag_decrypts(data, key.data):
                    tested_flag += 1
                    flags = [x.group(0).decode("latin1", "replace") for x in FLAG_RE.finditer(pt)]
                    if flags:
                        rows.append({"phase": "flag64k", "ct": view, "key": key.name, "method": method, "magic": "", "flags": "|".join(flags), "head_hex": pt[:64].hex()})
    with (out / "final_hits.csv").open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=["phase", "ct", "key", "method", "magic", "flags", "head_hex"])
        wr.writeheader()
        wr.writerows(rows)
    summary = {"ciphertext_count": len(cts), "key_count": len(keys), "tested_header": tested_header, "tested_flag": tested_flag, "hits": len(rows), "rows": rows}
    (out / "final_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
