#!/usr/bin/env python3
from __future__ import annotations

import itertools
import json
import string
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
info = json.loads((ATTEMPT / "current_instance/team_mask_34199.txt").read_text().split(" team=", 1)[1].split(" digest=", 1)[0].join(["{\"team\":\"", "\"}"]))

# More robustly parse the saved line.
line = (ATTEMPT / "current_instance/team_mask_34199.txt").read_text().splitlines()[0]
team_hex = line.split(" team=", 1)[1].split(" digest=", 1)[0]
digest = bytes.fromhex(line.split(" digest=", 1)[1])
team_bytes = bytes.fromhex(team_hex)
team_ascii = team_hex.encode()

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

alphabet = (string.ascii_letters + string.digits + "_{}-!@#$%^&*()+[]=;:,.?/").encode()
known = {0: ord("N"), 1: ord("H"), 2: ord("N"), 3: ord("C"), 4: ord("{")}


def rol8(x: int, n: int) -> int:
    n &= 7
    return ((x << n) | (x >> (8 - n))) & 255


def ror8(x: int, n: int) -> int:
    n &= 7
    return ((x >> n) | (x << (8 - n))) & 255


binops = {
    "xor": lambda a, b: a ^ b,
    "add": lambda a, b: (a + b) & 255,
    "sub": lambda a, b: (a - b) & 255,
    "subr": lambda a, b: (b - a) & 255,
}

immops = {
    "xorimm": lambda a, n: a ^ n,
    "addimm": lambda a, n: (a + n) & 255,
    "subimm": lambda a, n: (a - n) & 255,
    "rol": rol8,
    "ror": ror8,
}

unops = {
    "id": lambda a: a,
    "not": lambda a: a ^ 255,
    "neg": lambda a: (-a) & 255,
}


def candidates_for_ops(proof: bytes, op4, op5, op6, op10, op0, target_selector):
    possible = {}
    for rec_i, (pa, pb, qa, qb, imm, outoff) in enumerate(records):
        target = target_selector(outoff)
        vals = []
        for ca in alphabet:
            if pa in known and known[pa] != ca:
                continue
            for cb in alphabet:
                if pb in known and known[pb] != cb:
                    continue
                r0 = op4(ca, proof[qa % len(proof)])
                r2 = op5(cb, proof[qb % len(proof)])
                r2 = op6(r2, imm)
                r0 = op10(r0)
                out = op0(r0, r2)
                if out == target:
                    vals.append((ca, cb))
        if not vals:
            return None
        possible[(pa, pb)] = vals
    return possible


def assemble(possible):
    chars = ["?"] * 48
    for k, v in known.items():
        chars[k] = chr(v)
    for (pa, pb), vals in possible.items():
        # Keep deterministic if unique, otherwise mark count.
        if len(vals) == 1:
            chars[pa] = chr(vals[0][0])
            chars[pb] = chr(vals[0][1])
    return "".join(chars)


def main():
    proofs = [("team_hexbytes", team_bytes), ("team_ascii", team_ascii)]
    selectors = [
        ("digest_byte_at_outoff", lambda off: digest[off]),
        ("digest_byte_at_record", lambda off: digest[off // 4]),
        ("digest_byte_at_outoff_plus32", lambda off: digest[32 + off]),
        ("digest_byte_at_record_plus32", lambda off: digest[32 + off // 4]),
    ]
    hits = []
    for proof_name, proof in proofs:
        for sel_name, selector in selectors:
            for n4, f4 in binops.items():
                for n5, f5 in binops.items():
                    for n6, f6 in immops.items():
                        for n10, f10 in unops.items():
                            for n0, f0 in binops.items():
                                poss = candidates_for_ops(proof, f4, f5, f6, f10, f0, selector)
                                if poss is None:
                                    continue
                                total = 1
                                max_bucket = 0
                                for vals in poss.values():
                                    total *= len(vals)
                                    max_bucket = max(max_bucket, len(vals))
                                # Interesting if constraints are tight.
                                if total < 10_000_000 or max_bucket <= 8:
                                    flag_shape = assemble(poss)
                                    hits.append((total, max_bucket, proof_name, sel_name, n4, n5, n6, n10, n0, flag_shape, poss))
    hits.sort(key=lambda x: (x[0], x[1]))
    for hit in hits[:80]:
        total, max_bucket, proof_name, sel_name, n4, n5, n6, n10, n0, shape, poss = hit
        print("HIT", "total", total, "max", max_bucket, proof_name, sel_name, n4, n5, n6, n10, n0, "shape", shape)
        for pair, vals in poss.items():
            preview = ["".join(map(chr, v)) for v in vals[:12]]
            print(" ", pair, len(vals), preview)


if __name__ == "__main__":
    main()
