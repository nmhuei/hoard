#!/usr/bin/env python3
"""
Use known Stage 2/3 flags as ordering keys for Stage 1 predicate streams.

Prior work tried normal/sorted orders and cross-stage XOR keys. This tests a
different composition: a stage flag may key the row permutation, while the row
payload remains a simple one-bit or byte predicate.
"""
import hashlib
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"

STAGE2 = "NHNC{53c0nd_f14g_bu7_6767676767676767_41m057_501v3_7h3_ch41_k33p_g01ng_6767676767676767676767}"
STAGE3 = "NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}"
PREFIX = b"NHNC{"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")


def legendre(a, p):
    x = pow(a % p, (p - 1) // 2, p)
    return 1 if x == 1 else -1 if x == p - 1 else 0


def pack_bits(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        chunk = bits[i:i + 8]
        for j, b in enumerate(chunk):
            if msb:
                v |= (b & 1) << (7 - j)
            else:
                v |= (b & 1) << j
        out.append(v)
    return bytes(out)


def pack_7bits(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - 6, 7):
        v = 0
        chunk = bits[i:i + 7]
        for j, b in enumerate(chunk):
            if msb:
                v |= (b & 1) << (6 - j)
            else:
                v |= (b & 1) << j
        out.append(v)
    return bytes(out)


def printable95(vals):
    return bytes(32 + (v % 95) for v in vals)


def score_blob(blob):
    printable = sum(32 <= b < 127 for b in blob) / max(1, len(blob))
    hdist = min(
        sum(((blob[i] >> bit) & 1) != ((PREFIX[i] >> bit) & 1) for i in range(min(len(blob), len(PREFIX))) for bit in range(8)),
        40,
    )
    return printable, hdist


def order_rows(rows, key, mode):
    kb = key.encode()
    def digest(row):
        if mode == "idx":
            material = f"{row['idx']}".encode()
        elif mode == "cn":
            material = f"{row['c']}:{row['n']}".encode()
        elif mode == "factors":
            material = f"{row['p']}:{row['q']}:{row['idx']}".encode()
        elif mode == "logs":
            material = f"{row.get('lp_c')}:{row.get('lq_c')}:{row['idx']}".encode()
        else:
            material = json.dumps(row, sort_keys=True).encode()
        return hashlib.sha256(kb + b"|" + material).digest()
    return sorted(rows, key=digest)


def first_hit(blob):
    m = FLAG_RE.search(blob)
    if m:
        return m.group(0)
    pos = blob.find(PREFIX)
    if pos >= 0:
        return blob[pos:pos + 100]
    return None


def main():
    rows = json.loads(CACHE.read_text())
    print("KEYORD10_ROWS", len(rows))
    keys = {
        "stage2": STAGE2,
        "stage2_body": STAGE2[5:-1],
        "stage3": STAGE3,
        "stage3_body": STAGE3[5:-1],
        "stage23_concat": STAGE2 + STAGE3,
        "stage32_concat": STAGE3 + STAGE2,
        "onsec": "Unofficial ONsec crypto certificate",
        "jackoha": "jackoha",
        "chalports": "chal1:8000|chal2:13412|chal3:1337|chal4:6767",
    }
    for base, text in list(keys.items()):
        keys[base + "_sha256"] = hashlib.sha256(text.encode()).hexdigest()

    bit_features = {
        "jacobi_c": lambda r: 1 if legendre(r["c"], r["p"]) * legendre(r["c"], r["q"]) > 0 else 0,
        "qr_both": lambda r: 1 if legendre(r["c"], r["p"]) == 1 and legendre(r["c"], r["q"]) == 1 else 0,
        "qr_xor": lambda r: 1 if legendre(r["c"], r["p"]) != legendre(r["c"], r["q"]) else 0,
        "p_lt_q": lambda r: 1 if r["p"] < r["q"] else 0,
        "c_gt_half_n": lambda r: 1 if 2 * r["c"] > r["n"] else 0,
        "c_parity": lambda r: r["c"] & 1,
        "p_parity_log": lambda r: r["lp_c"] & 1,
        "q_parity_log": lambda r: r["lq_c"] & 1,
        "log_cmp": lambda r: 1 if r["lp_c"] < r["lq_c"] else 0,
        "cmod_cmp": lambda r: 1 if (r["c"] % r["p"]) < (r["c"] % r["q"]) else 0,
    }
    byte_features = {
        "c_low": lambda r: r["c"] & 0xff,
        "n_low": lambda r: r["n"] & 0xff,
        "p_low": lambda r: r["p"] & 0xff,
        "q_low": lambda r: r["q"] & 0xff,
        "cp_low": lambda r: (r["c"] % r["p"]) & 0xff,
        "cq_low": lambda r: (r["c"] % r["q"]) & 0xff,
        "logp_low": lambda r: r["lp_c"] & 0xff,
        "logq_low": lambda r: r["lq_c"] & 0xff,
        "gap_low": lambda r: abs(r["p"] - r["q"]) & 0xff,
        "psum_low": lambda r: (r["p"] + r["q"]) & 0xff,
    }

    best = []
    hits = []
    tested = 0
    for key_name, key in keys.items():
        for order_mode in ["idx", "cn", "factors", "logs", "full"]:
            ordered = order_rows(rows, key, order_mode)
            for feat_name, fn in bit_features.items():
                bits = [fn(r) & 1 for r in ordered]
                for pack_name, blob in [
                    ("bits_msb", pack_bits(bits, True)),
                    ("bits_lsb", pack_bits(bits, False)),
                    ("bits_msb_inv", pack_bits([b ^ 1 for b in bits], True)),
                    ("bits_lsb_inv", pack_bits([b ^ 1 for b in bits], False)),
                    ("ascii7_msb", pack_7bits(bits, True)),
                    ("ascii7_lsb", pack_7bits(bits, False)),
                ]:
                    tested += 1
                    hit = first_hit(blob)
                    printable, hdist = score_blob(blob)
                    best.append((hdist, -printable, key_name, order_mode, feat_name, pack_name, blob[:96]))
                    if hit:
                        hits.append((key_name, order_mode, feat_name, pack_name, hit))
            for feat_name, fn in byte_features.items():
                vals = [fn(r) for r in ordered]
                for enc_name, blob in [
                    ("raw", bytes(vals)),
                    ("print95", printable95(vals)),
                    ("xor67", bytes(v ^ 0x67 for v in vals)),
                    ("xor76", bytes(v ^ 0x76 for v in vals)),
                ]:
                    tested += 1
                    hit = first_hit(blob)
                    printable, hdist = score_blob(blob)
                    best.append((hdist, -printable, key_name, order_mode, feat_name, enc_name, blob[:96]))
                    if hit:
                        hits.append((key_name, order_mode, feat_name, enc_name, hit))

    print("KEYORD10_TESTED", tested)
    print("KEYORD10_HITS", len(hits))
    for rec in hits[:80]:
        key_name, order_mode, feat_name, enc_name, hit = rec
        print("KEYORD10_HIT", key_name, order_mode, feat_name, enc_name, repr(hit[:140]))
    print("KEYORD10_BEST_PREFIX")
    for hdist, neg_printable, key_name, order_mode, feat_name, enc_name, preview in sorted(best)[:40]:
        cleaned = "".join(chr(b) if 32 <= b < 127 else "." for b in preview)
        print("KEYORD10_BEST", hdist, f"{-neg_printable:.3f}", key_name, order_mode, feat_name, enc_name, cleaned)


if __name__ == "__main__":
    main()
