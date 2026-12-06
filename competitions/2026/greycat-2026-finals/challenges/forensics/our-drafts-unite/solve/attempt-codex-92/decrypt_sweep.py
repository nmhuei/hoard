#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import struct
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image

try:
    from Crypto.Cipher import AES, ARC4, ChaCha20, Salsa20
    from Crypto.Protocol.KDF import PBKDF2, scrypt
    from Crypto.Util import Counter
except Exception as exc:  # pragma: no cover
    raise SystemExit(f"missing pycryptodome dependency: {exc}")


MAGICS = {
    b"\x89PNG\r\n\x1a\n": "png",
    b"PK\x03\x04": "zip",
    b"PK\x05\x06": "zip-empty",
    b"PK\x07\x08": "zip-spanned",
    b"BZh": "bzip2",
    b"\x1f\x8b": "gzip",
    b"%PDF": "pdf",
    b"RIFF": "riff",
    b"7z\xbc\xaf\x27\x1c": "7z",
    b"\xfd7zXZ\x00": "xz",
}
FLAG_RE = re.compile(rb"grey\{[^}\r\n]{1,160}\}", re.I)


@dataclass(frozen=True)
class KeyMat:
    name: str
    data: bytes


@dataclass(frozen=True)
class CipherText:
    name: str
    data: bytes


def shannon_entropy(buf: bytes) -> float:
    if not buf:
        return 0.0
    counts = np.bincount(np.frombuffer(buf, dtype=np.uint8), minlength=256)
    probs = counts[counts > 0] / len(buf)
    return float(-(probs * np.log2(probs)).sum())


def printable_ratio(buf: bytes) -> float:
    if not buf:
        return 0.0
    good = sum(1 for b in buf if b in (9, 10, 13) or 32 <= b <= 126)
    return good / len(buf)


def header_hit(buf: bytes) -> str:
    for magic, label in MAGICS.items():
        if buf.startswith(magic):
            return label
    # Some modes can prepend an IV/header-like block; keep this small and structural.
    for magic, label in MAGICS.items():
        pos = buf[:512].find(magic)
        if pos >= 0:
            return f"{label}@{pos}"
    return ""


def read_rgb(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.uint8)


def pack_bits(bits: np.ndarray, bitorder: str) -> bytes:
    bits = np.asarray(bits, dtype=np.uint8).reshape(-1)
    extra = (-len(bits)) % 8
    if extra:
        bits = np.pad(bits, (0, extra), constant_values=0)
    return np.packbits(bits, bitorder=bitorder).tobytes()


def interleave_to_love_size(buf: bytes, target_len: int) -> bytes:
    if len(buf) == target_len:
        return buf
    if len(buf) < target_len:
        return (buf * (target_len // len(buf) + 1))[:target_len]
    return buf[:target_len]


def build_ciphertexts(love: np.ndarray, paint: np.ndarray, kid: np.ndarray) -> list[CipherText]:
    cts: list[CipherText] = []
    love_raw = love.tobytes()
    cts.append(CipherText("draft1_rgb_raw", love_raw))
    for idx, ch in enumerate("rgb"):
        cts.append(CipherText(f"draft1_{ch}_raw", love[:, :, idx].tobytes()))
    cts.append(CipherText("draft1_rgb_planar", np.moveaxis(love, 2, 0).tobytes()))

    signed = ((kid.astype(np.int16) - paint.astype(np.int16) + 8) & 7).astype(np.uint8)
    xor_low3 = ((kid ^ paint) & 7).astype(np.uint8)
    kid_low3 = (kid & 7).astype(np.uint8)
    paint_low3 = (paint & 7).astype(np.uint8)
    for label, arr in [
        ("resid_mod8_rgb_symbols", signed),
        ("xor_low3_rgb_symbols", xor_low3),
        ("kid_low3_rgb_symbols", kid_low3),
        ("paint_low3_rgb_symbols", paint_low3),
    ]:
        cts.append(CipherText(label + "_bytes", arr.tobytes()))
        for bitorder in ("big", "little"):
            bits3 = np.stack([(arr >> shift) & 1 for shift in (2, 1, 0)], axis=-1)
            cts.append(CipherText(f"{label}_3bit_{bitorder}", pack_bits(bits3, bitorder)))
            for shift in range(3):
                cts.append(CipherText(f"{label}_bit{shift}_{bitorder}", pack_bits((arr >> shift) & 1, bitorder)))

    # Cross-unite as ciphertext, not as endpoint: resize/crop draft2-derived streams to draft1 raw length.
    paint_crop = paint[: love.shape[0], : love.shape[1], :].copy()
    kid_crop = kid[: love.shape[0], : love.shape[1], :].copy()
    cts.append(CipherText("draft1_xor_paint_crop_rgb", (love ^ paint_crop).tobytes()))
    cts.append(CipherText("draft1_xor_kid_crop_rgb", (love ^ kid_crop).tobytes()))
    resid_bytes = signed.tobytes()
    cts.append(CipherText("draft1_xor_resid_tiled", bytes(a ^ b for a, b in zip(love_raw, interleave_to_love_size(resid_bytes, len(love_raw))))))
    return cts


def digest_mats(name: str, data: bytes) -> list[KeyMat]:
    out: list[KeyMat] = []
    for hname, fn in [
        ("sha256", hashlib.sha256),
        ("sha1", hashlib.sha1),
        ("md5", hashlib.md5),
        ("blake2s", hashlib.blake2s),
        ("blake2b", hashlib.blake2b),
    ]:
        out.append(KeyMat(f"{name}:{hname}", fn(data).digest()))
    return out


def build_keys(paint_path: Path, love_path: Path, paint: np.ndarray, love: np.ndarray) -> list[KeyMat]:
    keys: list[KeyMat] = []
    paint_file = paint_path.read_bytes()
    love_file = love_path.read_bytes()
    paint_pix = paint.tobytes()
    love_pix = love.tobytes()

    for label, data in [
        ("paint_file", paint_file),
        ("paint_pixels", paint_pix),
        ("paint_png_after_sig", paint_file[8:]),
        ("paint_idatish_after_33", paint_file[33:]),
        ("love_file_reverse_key", love_file),
        ("love_pixels_reverse_key", love_pix),
    ]:
        keys.extend(digest_mats(label, data))
        for off in (0, 8, 16, 24, 33, 67, 256, 1024):
            for n in (16, 24, 32):
                chunk = data[off : off + n]
                if len(chunk) == n:
                    keys.append(KeyMat(f"{label}:direct_off{off}_len{n}", chunk))

    phrases = [
        "Verso", "verso", "Monoco", "monoco", "Lumiere", "Lumière", "lumiere",
        "Clair Obscur", "clair obscur", "Clair Obscur Expedition 33",
        "Expedition 33", "expedition33", "a life to love", "a_life_to_love",
        "a life to paint", "a_life_to_paint", "our drafts unite", "unite",
        "67", "sixty seven", "67 kid", "magnum opus", "Greyhats", "greyhats",
        "Verso Monoco", "Monoco Verso", "Lumiere Verso Monoco",
    ]
    salts = [
        b"",
        b"our-drafts-unite",
        b"a_life_to_paint",
        b"a_life_to_love",
        hashlib.sha256(paint_file).digest()[:16],
        hashlib.sha256(paint_pix).digest()[:16],
    ]
    for phrase in phrases:
        raw = phrase.encode("utf-8")
        keys.append(KeyMat(f"phrase:{phrase}:raw", raw))
        keys.extend(digest_mats(f"phrase:{phrase}", raw))
        for salt in salts:
            salt_name = salt.hex()[:8] if salt else "empty"
            keys.append(KeyMat(f"phrase:{phrase}:pbkdf2:{salt_name}", PBKDF2(raw, salt or b"salt", dkLen=32, count=1000)))
            keys.append(KeyMat(f"phrase:{phrase}:scrypt:{salt_name}", scrypt(raw, salt or b"salt", key_len=32, N=2**12, r=8, p=1)))

    # Deduplicate by bytes but preserve the first useful name.
    seen: set[bytes] = set()
    uniq: list[KeyMat] = []
    for k in keys:
        if len(k.data) < 3:
            continue
        if k.data in seen:
            continue
        seen.add(k.data)
        uniq.append(k)
    return uniq


def key_sizes(key: bytes) -> list[bytes]:
    out = []
    for n in (16, 24, 32):
        if len(key) >= n:
            out.append(key[:n])
        else:
            out.append(hashlib.sha256(key).digest()[:n])
    # Keep unique.
    ret = []
    seen = set()
    for item in out:
        if item not in seen:
            seen.add(item)
            ret.append(item)
    return ret


def xor_repeating(ct: bytes, key: bytes, limit: int | None = None) -> bytes:
    n = len(ct) if limit is None else min(len(ct), limit)
    k = key
    return bytes(ct[i] ^ k[i % len(k)] for i in range(n))


def decrypt_prefixes(ct: bytes, key: bytes, key_name: str) -> list[tuple[str, bytes]]:
    n = min(len(ct), 4096)
    prefix = ct[:n]
    out: list[tuple[str, bytes]] = []
    for k in key_sizes(key):
        bits = len(k) * 8
        out.append((f"aes-{bits}-ecb", AES.new(k, AES.MODE_ECB).decrypt(prefix[: n - (n % 16)])))
        for iv_name, iv in [
            ("zero", b"\0" * 16),
            ("ct0", ct[:16].ljust(16, b"\0")),
            ("keyhash", hashlib.sha256(key + b"iv").digest()[:16]),
            ("namehash", hashlib.sha256(key_name.encode()).digest()[:16]),
        ]:
            usable = prefix[: n - (n % 16)]
            out.append((f"aes-{bits}-cbc:{iv_name}", AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)))
            ctr = Counter.new(128, initial_value=int.from_bytes(iv, "big"))
            out.append((f"aes-{bits}-ctr:{iv_name}", AES.new(k, AES.MODE_CTR, counter=ctr).decrypt(prefix)))
    for nonce_name, nonce in [
        ("zero8", b"\0" * 8),
        ("ct0_8", ct[:8].ljust(8, b"\0")),
        ("keyhash8", hashlib.sha256(key + b"nonce").digest()[:8]),
    ]:
        out.append((f"chacha20:{nonce_name}", ChaCha20.new(key=hashlib.sha256(key).digest(), nonce=nonce).decrypt(prefix)))
        out.append((f"salsa20:{nonce_name}", Salsa20.new(key=hashlib.sha256(key).digest()[:32], nonce=nonce).decrypt(prefix)))
    out.append(("rc4", ARC4.new(key).decrypt(prefix)))
    out.append(("repeating_xor_external_key", xor_repeating(prefix, key)))
    return out


def decrypt_full(method: str, ct: bytes, key: bytes, key_name: str) -> bytes:
    if method.startswith("aes-"):
        bits = int(method.split("-", 2)[1])
        k = key_sizes(key)[{128: 0, 192: 1, 256: 2}[bits]]
        if "-ecb" in method:
            usable = ct[: len(ct) - (len(ct) % 16)]
            return AES.new(k, AES.MODE_ECB).decrypt(usable)
        iv_tag = method.split(":", 1)[1]
        if iv_tag == "zero":
            iv = b"\0" * 16
        elif iv_tag == "ct0":
            iv = ct[:16].ljust(16, b"\0")
        elif iv_tag == "keyhash":
            iv = hashlib.sha256(key + b"iv").digest()[:16]
        else:
            iv = hashlib.sha256(key_name.encode()).digest()[:16]
        if "-cbc" in method:
            usable = ct[: len(ct) - (len(ct) % 16)]
            return AES.new(k, AES.MODE_CBC, iv=iv).decrypt(usable)
        ctr = Counter.new(128, initial_value=int.from_bytes(iv, "big"))
        return AES.new(k, AES.MODE_CTR, counter=ctr).decrypt(ct)
    if method.startswith("chacha20:"):
        tag = method.split(":", 1)[1]
        nonce = b"\0" * 8 if tag == "zero8" else ct[:8].ljust(8, b"\0") if tag == "ct0_8" else hashlib.sha256(key + b"nonce").digest()[:8]
        return ChaCha20.new(key=hashlib.sha256(key).digest(), nonce=nonce).decrypt(ct)
    if method.startswith("salsa20:"):
        tag = method.split(":", 1)[1]
        nonce = b"\0" * 8 if tag == "zero8" else ct[:8].ljust(8, b"\0") if tag == "ct0_8" else hashlib.sha256(key + b"nonce").digest()[:8]
        return Salsa20.new(key=hashlib.sha256(key).digest()[:32], nonce=nonce).decrypt(ct)
    if method == "rc4":
        return ARC4.new(key).decrypt(ct)
    if method == "repeating_xor_external_key":
        return xor_repeating(ct, key)
    raise ValueError(method)


def score_plain(buf: bytes) -> tuple[str, float, float, str]:
    head = buf[:512]
    flag = FLAG_RE.search(buf[:4096])
    magic = header_hit(head)
    pr = printable_ratio(head)
    ent = shannon_entropy(head)
    reason = ""
    if flag:
        reason = f"flag:{flag.group(0).decode('latin1', 'replace')}"
    elif magic:
        reason = f"magic:{magic}"
    elif pr > 0.86 and ent < 6.2:
        reason = f"printable:{pr:.3f}:entropy:{ent:.3f}"
    elif ent < 4.2:
        reason = f"low_entropy:{ent:.3f}:printable:{pr:.3f}"
    return reason, pr, ent, magic


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", type=Path, default=Path("inputs"))
    ap.add_argument("--outputs", type=Path, default=Path("outputs"))
    ap.add_argument("--max-promote", type=int, default=300)
    args = ap.parse_args()
    args.outputs.mkdir(parents=True, exist_ok=True)
    promoted_dir = args.outputs / "promoted"
    promoted_dir.mkdir(exist_ok=True)

    love_path = args.inputs / "a_life_to_love.png"
    paint_path = args.inputs / "a_life_to_paint.png"
    kid_path = args.inputs / "modified_67_kid.png"
    love, paint, kid = read_rgb(love_path), read_rgb(paint_path), read_rgb(kid_path)
    cts = build_ciphertexts(love, paint, kid)
    keys = build_keys(paint_path, love_path, paint, love)

    summary = {
        "love_shape": list(love.shape),
        "paint_shape": list(paint.shape),
        "kid_shape": list(kid.shape),
        "ciphertexts": [
            {
                "name": ct.name,
                "len": len(ct.data),
                "aes_aligned": len(ct.data) % 16 == 0,
                "entropy_first64k": shannon_entropy(ct.data[:65536]),
            }
            for ct in cts
        ],
        "key_count": len(keys),
    }
    (args.outputs / "setup_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    rows = []
    hits = []
    tested = 0
    for ct in cts:
        for km in keys:
            for method, pt in decrypt_prefixes(ct.data, km.data, km.name):
                tested += 1
                reason, pr, ent, magic = score_plain(pt)
                if reason:
                    rows.append({
                        "ct": ct.name, "ct_len": len(ct.data), "key": km.name,
                        "key_len": len(km.data), "method": method, "reason": reason,
                        "printable_first512": f"{pr:.6f}", "entropy_first512": f"{ent:.6f}",
                        "magic": magic, "head_hex": pt[:64].hex(),
                        "head_latin1": pt[:64].decode("latin1", "replace"),
                    })
                    if len(hits) < args.max_promote:
                        full = decrypt_full(method, ct.data, km.data, km.name)
                        out_name = f"hit_{len(hits):04d}.bin"
                        (promoted_dir / out_name).write_bytes(full)
                        hits.append({**rows[-1], "file": str(promoted_dir / out_name)})

    with (args.outputs / "candidate_hits.csv").open("w", newline="", encoding="utf-8") as fh:
        fieldnames = ["ct", "ct_len", "key", "key_len", "method", "reason", "printable_first512", "entropy_first512", "magic", "head_hex", "head_latin1"]
        wr = csv.DictWriter(fh, fieldnames=fieldnames)
        wr.writeheader()
        wr.writerows(rows)
    (args.outputs / "promoted_hits.json").write_text(json.dumps(hits, indent=2), encoding="utf-8")
    (args.outputs / "run_stats.json").write_text(json.dumps({"tested_prefixes": tested, "candidate_rows": len(rows), "promoted": len(hits)}, indent=2), encoding="utf-8")
    print(json.dumps({"tested_prefixes": tested, "candidate_rows": len(rows), "promoted": len(hits)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
