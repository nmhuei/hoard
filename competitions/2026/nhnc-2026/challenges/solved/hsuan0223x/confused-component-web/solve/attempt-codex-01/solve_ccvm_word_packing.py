#!/usr/bin/env python3
from __future__ import annotations

import itertools
import string
from pathlib import Path

line = (Path("solve/attempt-codex-01/current_instance/team_mask_34199.txt").read_text().splitlines()[0])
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
alphabet = (string.ascii_letters + string.digits + "_{}-").encode()


def rol32(x, n):
    n &= 31
    return ((x << n) | (x >> (32 - n))) & 0xffffffff


def ror32(x, n):
    n &= 31
    return ((x >> n) | (x << (32 - n))) & 0xffffffff


def words_at(off):
    return [
        ("lo", int.from_bytes(digest[off:off+4], "little")),
        ("be", int.from_bytes(digest[off:off+4], "big")),
        ("lo32", int.from_bytes(digest[32+off:32+off+4], "little")),
        ("be32", int.from_bytes(digest[32+off:32+off+4], "big")),
    ]


def transforms(x, imm):
    return [
        ("id", x),
        ("not", x ^ 0xffffffff),
        ("rol", rol32(x, imm)),
        ("ror", ror32(x, imm)),
        ("addimm", (x + imm) & 0xffffffff),
        ("xorimm", x ^ imm),
        ("mulimm", (x * imm) & 0xffffffff),
        ("mix1", (x ^ rol32(x, imm)) & 0xffffffff),
        ("mix2", (x + rol32(x, imm)) & 0xffffffff),
    ]


def main():
    for proof_name, proof in proofs:
        for perm in itertools.permutations(range(4)):
            # record0 known bytes: payload[0]='N', payload[4]='{', proof0/1.
            pa, pb, qa, qb, imm, outoff = records[0]
            vals = [known[pa], known[pb], proof[qa % len(proof)], proof[qb % len(proof)]]
            packed = bytes(vals[i] for i in perm)
            bases = [("le", "little", int.from_bytes(packed, "little")), ("be", "big", int.from_bytes(packed, "big"))]
            for base_name, byteorder, base in bases:
                for trans_name, got in transforms(base, imm):
                    for target_name, target in words_at(outoff):
                        delta_add = (target - got) & 0xffffffff
                        delta_xor = target ^ got
                        # Apply same transform and same constant to every record; see if it yields tight printable pairs.
                        for mode, delta in [("add", delta_add), ("xor", delta_xor)]:
                            possible = {}
                            ok = True
                            for rec_i, (pa, pb, qa, qb, imm, outoff) in enumerate(records):
                                targets = dict(words_at(outoff))
                                target = targets[target_name]
                                vals_here = []
                                for ca in alphabet:
                                    if pa in known and known[pa] != ca:
                                        continue
                                    for cb in alphabet:
                                        if pb in known and known[pb] != cb:
                                            continue
                                        arr = [ca, cb, proof[qa % len(proof)], proof[qb % len(proof)]]
                                        packed = bytes(arr[i] for i in perm)
                                        base = int.from_bytes(packed, byteorder)
                                        got2 = dict(transforms(base, imm))[trans_name]
                                        got2 = ((got2 + delta) & 0xffffffff) if mode == "add" else (got2 ^ delta)
                                        if got2 == target:
                                            vals_here.append((ca, cb))
                                if not vals_here:
                                    ok = False
                                    break
                                possible[(pa, pb)] = vals_here
                            if ok:
                                total = 1
                                for v in possible.values():
                                    total *= len(v)
                                if total < 1_000_000:
                                    print("HIT", proof_name, "perm", perm, base_name, trans_name, target_name, mode, hex(delta), "total", total)
                                    for pair, vals in possible.items():
                                        print(" ", pair, len(vals), ["".join(map(chr, v)) for v in vals[:20]])


if __name__ == "__main__":
    main()
