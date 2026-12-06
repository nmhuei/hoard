#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import socket
import struct
import time
from pathlib import Path

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA


HOST = "8875cf0267a7c5510933aebf9de827b9.chals.sekai.team"
PORT = 1337
BUILD = "CHIBILE-R3-20260615"

RSA_N = int(
    "d460ce918e9898c8dab3fb406bc6c7065ea18a6d9adc36a7ca9aa0f0fc93dc02"
    "bf0ba54237c51df0fb5aa5bb1c9d50e955536a906578f5c58f4561c484fbcf6323"
    "eb1acb057072a37f89d81acbd03ae4c7ed3195feedcb17006c4350c2eed2890790"
    "467e42d0b98b263a901e741819e39e445fc25a19e0be60df69ff5c3426bfdaa247"
    "6aa7be84d5745b02e7d451a09fefcf8e73b79ba1255b79202cf45a8acffd6eef5"
    "9d500fdd108125d8b0164925d8c2658fb9f334502ec50f69f85345b3dfaadb6a27"
    "263550a657a38543171958ba2b8176add7331f7c6ba07d019ecc7b0c09d0c963e6"
    "f61b0323ef7c979d0a5cbb3fac555f9b6fac9da7b2bd4e3b84bbb",
    16,
)
RSA_E = 0x10001

UM_BASE = bytes.fromhex("bb41607fc79bd502145ec8cd92ce5e205e13e8fc9f16da18f2e441c81c0b5789")
UM_BK = bytes.fromhex("9a47d31eb8056cf283217eca4d901b665fe80ab377c429d13ca6528b14ff9d70")
KM_BK = bytes.fromhex("4e912cd763ba18ef057ac3398651fd20a8146dbf429ed037cb60851cf32974ae")
ALPHABET = set(b"ABCDEFGHJKLMNPQRSTUVWXYZ23456789")


def pkcs7_pad(data: bytes) -> bytes:
    n = 16 - (len(data) % 16)
    return data + bytes([n]) * n


def pkcs7_unpad(data: bytes) -> bytes:
    if not data or data[-1] == 0 or data[-1] > 16:
        raise ValueError("bad PKCS7 padding")
    n = data[-1]
    if data[-n:] != bytes([n]) * n:
        raise ValueError("bad PKCS7 padding bytes")
    return data[:-n]


def stream_xor(data: bytes, sx_key: bytes, phase_nonce: bytes) -> bytes:
    out = bytearray(data)
    for block in range((len(out) + 31) // 32):
        ks = hmac.new(sx_key, phase_nonce + struct.pack("<Q", block), hashlib.sha256).digest()
        start = block * 32
        for j, b in enumerate(ks[: len(out) - start]):
            out[start + j] ^= b
    return bytes(out)


def recv_exact(sock: socket.socket, n: int) -> bytes:
    chunks = []
    got = 0
    while got < n:
        chunk = sock.recv(n - got)
        if not chunk:
            raise EOFError(f"socket closed after {got}/{n} bytes")
        chunks.append(chunk)
        got += len(chunk)
    return b"".join(chunks)


def send_json(obj: dict[str, object], phase_nonce: bytes, timeout: float = 10.0) -> bytes:
    aes_key = os.urandom(32)
    mac_key = os.urandom(32)
    sx_key = os.urandom(32)
    aes_iv = os.urandom(16)

    plain = json.dumps(obj, separators=(",", ":")).encode()
    transformed = stream_xor(plain, sx_key, phase_nonce)
    cipher = AES.new(aes_key, AES.MODE_CBC, aes_iv).encrypt(pkcs7_pad(transformed))

    rsa = RSA.construct((RSA_N, RSA_E))
    rsa_ct = PKCS1_OAEP.new(rsa, hashAlgo=SHA256).encrypt(aes_key + mac_key + sx_key + phase_nonce)
    pkt = b"CBL2" + phase_nonce + rsa_ct + aes_iv + cipher
    pkt += hmac.new(mac_key, pkt, hashlib.sha256).digest()

    with socket.create_connection((HOST, PORT), timeout=timeout) as sock:
        sock.settimeout(timeout)
        sock.sendall(struct.pack("<I", len(pkt)) + pkt)
        resp_len = struct.unpack("<I", recv_exact(sock, 4))[0]
        resp = recv_exact(sock, resp_len)

    if len(resp) < 4 + 16 + 32 or resp[:4] != b"CBR2":
        raise ValueError(f"bad response header/length: len={len(resp)} prefix={resp[:16]!r}")
    want = hmac.new(mac_key, resp[:-32], hashlib.sha256).digest()
    if not hmac.compare_digest(want, resp[-32:]):
        raise ValueError("bad response hmac")
    response_iv = resp[4:20]
    response_cipher = resp[20:-32]
    response_transformed = pkcs7_unpad(AES.new(aes_key, AES.MODE_CBC, response_iv).decrypt(response_cipher))
    return stream_xor(response_transformed, sx_key, phase_nonce)


def phase1_nonce(nonce: bytes, um_key: bytes, pid: int, ts: int) -> dict[str, object]:
    um = hmac.new(um_key, b"UM-ATTEST" + nonce, hashlib.sha256).digest()
    inner = hmac.new(b"CHIBILE-GATE-V1", um + KM_BK, hashlib.sha256).digest()
    km = hmac.new(inner, b"KM-ATTEST" + nonce, hashlib.sha256).digest()
    return {
        "phase": 1,
        "nonce": nonce.hex(),
        "um_attest": um.hex(),
        "km_attest": km.hex(),
        "pid": pid,
        "ts": ts,
        "client_build": BUILD,
    }


def rotl8(x: int, n: int) -> int:
    return ((x << n) | (x >> (8 - n))) & 0xFF


def rotr8(x: int, n: int) -> int:
    return ((x >> n) | (x << (8 - n))) & 0xFF


def bytes_from_field(value: str) -> bytes:
    value = value.strip()
    try:
        return bytes.fromhex(value)
    except ValueError:
        import base64

        return base64.b64decode(value, validate=True)


def user_secret(bk: bytes, lh: bytes, c: bytes) -> bytes:
    dk = hmac.new(bk, lh, hashlib.sha256).digest()
    out = bytearray()
    for i, byte in enumerate(c):
        ks = hmac.new(dk, b"UM-KS" + struct.pack("<I", i // 32), hashlib.sha256).digest()
        out.append(rotl8(byte ^ ks[i % 32], 3) ^ bk[i % 32])
    return bytes(out)


def kernel_secret(bk: bytes, lh: bytes, c: bytes) -> bytes:
    dk = hmac.new(bk, lh, hashlib.sha256).digest()
    out = bytearray()
    for i, byte in enumerate(c):
        ks = hmac.new(dk, b"KM-KS" + struct.pack("<I", i // 32), hashlib.sha256).digest()
        out.append(rotr8(byte ^ dk[(i * 7) % 32], 3) ^ ks[i % 32])
    return bytes(out)


def decode_phase1(inner: bytes) -> tuple[dict[str, str], str, str]:
    if not inner.startswith(b"CBM1"):
        raise ValueError(f"phase1 response missing CBM1: {inner[:32]!r}")
    obj = json.loads(inner[4:].decode())
    print("phase1-object=" + json.dumps(obj, separators=(",", ":")))
    need = {"sid", "c_um", "lh_um", "c_km", "lh_km"}
    missing = need - set(obj)
    if missing:
        raise ValueError(f"phase1 response missing {sorted(missing)}: {obj}")
    typed_um = user_secret(UM_BK, bytes_from_field(obj["lh_um"]), bytes_from_field(obj["c_um"]))
    typed_km = kernel_secret(KM_BK, bytes_from_field(obj["lh_km"]), bytes_from_field(obj["c_km"]))
    for name, secret in (("typed_um", typed_um), ("typed_km", typed_km)):
        if len(secret) != 12 or any(c not in ALPHABET for c in secret):
            raise ValueError(f"{name} failed alphabet/length check: {secret!r}")
    return obj, typed_um.decode(), typed_km.decode()


def run(out_dir: Path, um_key: bytes, pid: int, ts_ms: bool) -> None:
    nonce = os.urandom(16)
    ts = int(time.time() * 1000) if ts_ms else int(time.time())
    p1 = phase1_nonce(nonce, um_key, pid, ts)
    print(f"phase1-json={json.dumps(p1, separators=(',', ':'))}")
    print(f"phase1-json-nonce={nonce.hex()}")
    inner1 = send_json(p1, nonce)
    print(f"phase1-inner={inner1[:4]!r} len={len(inner1)}")
    obj, typed_um, typed_km = decode_phase1(inner1)
    (out_dir / "phase1.json").write_text(json.dumps(obj, indent=2) + "\n")
    print(f"sid={obj['sid']}")
    print(f"typed_um={typed_um}")
    print(f"typed_km={typed_km}")

    nonce2 = os.urandom(16)
    p2 = {
        "phase": 2,
        "nonce": nonce2.hex(),
        "sid": obj["sid"],
        "typed_um": typed_um,
        "typed_km": typed_km,
        "ts": int(time.time()),
        "client_build": BUILD,
    }
    inner2 = send_json(p2, nonce2)
    print(f"phase2-inner={inner2[:4]!r} len={len(inner2)}")
    if not inner2.startswith(b"CBF2"):
        raise ValueError(f"phase2 response missing CBF2: {inner2[:64]!r}")
    png = inner2[4:]
    out_png = out_dir / "phase2_flag.png"
    out_png.write_bytes(png)
    print(f"wrote={out_png}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=Path(__file__).resolve().parent, type=Path)
    parser.add_argument("--um-key", default=UM_BASE.hex(), help="hex key for UM-ATTEST HMAC")
    parser.add_argument("--pid", default=os.getpid(), type=int)
    parser.add_argument("--ts-ms", action="store_true")
    args = parser.parse_args()
    run(args.out_dir, bytes.fromhex(args.um_key), args.pid, args.ts_ms)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
