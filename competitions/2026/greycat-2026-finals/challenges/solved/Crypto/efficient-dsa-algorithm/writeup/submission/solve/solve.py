#!/usr/bin/env python3
from __future__ import annotations

import ast
import os
from hashlib import sha256
from itertools import cycle
from pathlib import Path


P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 55066263022277343669578718895168534326250603453777594175500187360389116729240
GY = 32670510020758816978083085130507043184471273380659243275938904335757337482424


def inv_mod(x: int, mod: int) -> int:
    return pow(x % mod, -1, mod)


def point_add(p1: tuple[int, int] | None, p2: tuple[int, int] | None) -> tuple[int, int] | None:
    if p1 is None:
        return p2
    if p2 is None:
        return p1

    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1) * inv_mod(2 * y1, P) % P
    else:
        lam = (y2 - y1) * inv_mod(x2 - x1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return x3, y3


def point_mul(k: int, point: tuple[int, int] = (GX, GY)) -> tuple[int, int] | None:
    acc = None
    cur: tuple[int, int] | None = point
    while k:
        if k & 1:
            acc = point_add(acc, cur)
        cur = point_add(cur, cur)
        k >>= 1
    return acc


def parse_output(path: Path) -> dict[str, object]:
    values: dict[str, object] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, raw = line.split(" = ", 1)
        if raw.startswith("0x"):
            values[key] = int(raw, 16)
        elif raw.startswith(("b'", "'")):
            values[key] = ast.literal_eval(raw)
        else:
            values[key] = ast.literal_eval(raw)
    return values


def recover_mask(bits: list[int]) -> int:
    rows: list[int] = []
    for t in range(len(bits) - 32):
        coeff = 0
        for j in range(32):
            coeff |= bits[t + j] << j
        rows.append(coeff | (bits[t + 32] << 32))

    pivot_for_col: dict[int, int] = {}
    row = 0
    for col in range(32):
        pivot = next((i for i in range(row, len(rows)) if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        for i in range(len(rows)):
            if i != row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row]
        pivot_for_col[col] = row
        row += 1

    for packed in rows:
        if (packed & ((1 << 32) - 1)) == 0 and ((packed >> 32) & 1):
            raise ValueError("inconsistent LFSR equations")
    if len(pivot_for_col) != 32:
        raise ValueError(f"LFSR mask is not unique: rank={len(pivot_for_col)}")

    mask = 0
    for col, pivot in pivot_for_col.items():
        mask |= ((rows[pivot] >> 32) & 1) << col
    return mask


def extend_lfsr(bits: list[int], mask: int, total: int) -> list[int]:
    out = bits[:]
    while len(out) < total:
        t = len(out) - 32
        feedback = 0
        for j in range(32):
            feedback ^= ((mask >> j) & 1) & out[t + j]
        out.append(feedback)
    return out


def main() -> None:
    challenge_dir = Path(__file__).resolve().parents[2]
    output_path = challenge_dir / "handout" / "dist-efficient_dsa_algorithm" / "output.txt"
    data = parse_output(output_path)

    leak = [int(c) for c in data["lfsr_output"]]
    mask = recover_mask(leak)
    stream = extend_lfsr(leak, mask, 96 + 256)
    k = int("".join(map(str, stream[96 : 96 + 256])), 2) % N
    if k == 0:
        raise ValueError("recovered zero nonce")

    message = data["message"]
    assert isinstance(message, bytes)
    z = int.from_bytes(sha256(message).digest(), "big") % N
    r = int(data["r"])
    s = int(data["s"])
    d = ((s * k - z) * inv_mod(r, N)) % N

    nonce_point = point_mul(k)
    if nonce_point is None or nonce_point[0] % N != r:
        raise ValueError("nonce did not reproduce signature r")
    public_point = point_mul(d)
    expected_pub = (int(data["public_key_x"]), int(data["public_key_y"]))
    if public_point != expected_pub:
        raise ValueError("private key did not reproduce public key")

    ciphertext = bytes.fromhex(str(data["ciphertext"]))
    key = sha256(d.to_bytes(32, "big")).digest()
    flag = bytes(a ^ b for a, b in zip(ciphertext, cycle(key)))
    text = flag.decode("ascii")
    if not (text.startswith("grey{") and text.endswith("}")):
        raise ValueError(f"decoded text does not match flag format: {text!r}")

    print(f"mask = 0x{mask:08x}")
    print(f"k = 0x{k:064x}")
    print(f"d = 0x{d:064x}")
    print(f"flag = {text}")
    nonce = os.environ.get("VERIFY_NONCE")
    if nonce:
        print(f"verify_nonce = {nonce}")
        print(f"verify_flag = {text}")


if __name__ == "__main__":
    main()
