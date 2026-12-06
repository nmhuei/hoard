#!/usr/bin/env python3
from __future__ import annotations

import itertools
import string
from pathlib import Path

line = Path("solve/attempt-codex-01/current_instance/team_mask_34199.txt").read_text().splitlines()[0]
team_hex = line.split(" team=", 1)[1].split(" digest=", 1)[0]
digest = bytes.fromhex(line.split(" digest=", 1)[1])
proofs = [("team_hexbytes", bytes.fromhex(team_hex)), ("team_ascii", team_hex.encode())]

records = [
    (0, 4, 0, 1, 7, 0),
    (7, 11, 2, 3, 8, 4),
    (14, 18, 4, 5, 9, 8),
    (21, 25, 6, 7, 10, 12),
    (28, 32, 8, 9, 11, 16),
    (35, 39, 10, 11, 12, 20),
    (42, 46, 12, 13, 13, 24),
    (1, 5, 14, 15, 14, 28),
]
known = {0: ord("N"), 1: ord("H"), 2: ord("N"), 3: ord("C"), 4: ord("{")}
alphabet = (string.ascii_letters + string.digits + "_{}-!").encode()


def rol32(x, n):
    n &= 31
    return ((x << n) | (x >> (32 - n))) & 0xffffffff


def ror32(x, n):
    n &= 31
    return ((x >> n) | (x << (32 - n))) & 0xffffffff


def packers(c, q):
    return {
        "cq_be": (c << 8) | q,
        "qc_be": (q << 8) | c,
        "cq_le": c | (q << 8),
        "qc_le": q | (c << 8),
        "xor": c ^ q,
        "add": (c + q) & 0xffff,
        "sub": (c - q) & 0xffff,
    }


def target_words(off):
    return {
        "lo": int.from_bytes(digest[off:off+4], "little"),
        "be": int.from_bytes(digest[off:off+4], "big"),
        "lo32": int.from_bytes(digest[32+off:32+off+4], "little"),
        "be32": int.from_bytes(digest[32+off:32+off+4], "big"),
    }


def trans(v, imm):
    return {
        "id": v,
        "shl16": (v << 16) & 0xffffffff,
        "rol_imm": rol32(v, imm),
        "ror_imm": ror32(v, imm),
        "rol_16": rol32(v, 16),
        "mul_imm": (v * imm) & 0xffffffff,
        "mul_0x101": (v * 0x101) & 0xffffffff,
        "mul_0x10001": (v * 0x10001) & 0xffffffff,
    }


def combines(a, b):
    return {
        "or": (a | b) & 0xffffffff,
        "xor": (a ^ b) & 0xffffffff,
        "add": (a + b) & 0xffffffff,
        "sub": (a - b) & 0xffffffff,
    }


def main():
    for proof_name, proof in proofs:
        for pack1 in ["cq_be", "qc_be", "cq_le", "qc_le", "xor", "add", "sub"]:
            for pack2 in ["cq_be", "qc_be", "cq_le", "qc_le", "xor", "add", "sub"]:
                for tr1 in ["id", "shl16", "rol_imm", "ror_imm", "rol_16", "mul_imm", "mul_0x101", "mul_0x10001"]:
                    for tr2 in ["id", "shl16", "rol_imm", "ror_imm", "rol_16", "mul_imm", "mul_0x101", "mul_0x10001"]:
                        for comb in ["or", "xor", "add", "sub"]:
                            for target_name in ["lo", "be", "lo32", "be32"]:
                                possible = {}
                                ok = True
                                for pa, pb, qa, qb, imm, outoff in records:
                                    target = target_words(outoff)[target_name]
                                    vals = []
                                    for ca in alphabet:
                                        if pa in known and known[pa] != ca:
                                            continue
                                        for cb in alphabet:
                                            if pb in known and known[pb] != cb:
                                                continue
                                            q1 = proof[qa % len(proof)]
                                            q2 = proof[qb % len(proof)]
                                            v1 = trans(packers(ca, q1)[pack1], imm)[tr1]
                                            v2 = trans(packers(cb, q2)[pack2], imm)[tr2]
                                            if combines(v1, v2)[comb] == target:
                                                vals.append((ca, cb))
                                    if not vals:
                                        ok = False
                                        break
                                    possible[(pa, pb)] = vals
                                if ok:
                                    total = 1
                                    for vals in possible.values():
                                        total *= len(vals)
                                    if total < 1000000:
                                        print("HIT", proof_name, pack1, tr1, pack2, tr2, comb, target_name, "total", total)
                                        for pair, vals in possible.items():
                                            print(" ", pair, len(vals), ["".join(map(chr, x)) for x in vals[:20]])


if __name__ == "__main__":
    main()
