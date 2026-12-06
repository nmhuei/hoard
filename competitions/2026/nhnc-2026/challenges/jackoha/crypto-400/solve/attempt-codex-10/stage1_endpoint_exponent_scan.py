#!/usr/bin/env python3
"""
Test challenge-endpoint constants as RSA exponents.

This is narrower than previous broad static scans: use numbers surfaced only by
the live three-stage protocol/challenge wording (ports, EC parameters, repeated
6767 motif) as public exponents or verifier exponents, then carve assembled
streams for strict flags.
"""
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")


def invmod(a, m):
    return pow(a, -1, m)


def int_to_min_bytes(x):
    if x == 0:
        return b"\x00"
    return x.to_bytes((x.bit_length() + 7) // 8, "big")


def scan_blob(label, blob, hits):
    for m in FLAG_RE.finditer(blob):
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0 and not any(h[0] == label for h in hits):
        hits.append((label + ":loose", blob[pos:pos + 120]))


def printable_preview(blob, limit=96):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob[:limit])


def main():
    rows = json.loads(CACHE.read_text())
    exponents = sorted(set([
        607, 650, 1105, 1337, 6767, 8000, 13412, 676767,
        607650, 13371337, 134126767, 80006767,
        len(rows), 896, 112, 128,
    ]))
    print("EPORT10_ROWS", len(rows))
    print("EPORT10_EXPONENTS", ",".join(map(str, exponents)))
    hits = []
    summaries = []
    orders = {
        "file": rows,
        "reverse": list(reversed(rows)),
        "by_c": sorted(rows, key=lambda r: r["c"]),
        "by_n": sorted(rows, key=lambda r: r["n"]),
        "by_p": sorted(rows, key=lambda r: r["p"]),
        "by_q": sorted(rows, key=lambda r: r["q"]),
    }

    for e in exponents:
        dec_records = []
        ver_records = []
        decryptable = 0
        for r in rows:
            phi = (r["p"] - 1) * (r["q"] - 1)
            lam = math.lcm(r["p"] - 1, r["q"] - 1)
            m_dec = None
            for mod_name, mod in [("lambda", lam), ("phi", phi)]:
                if math.gcd(e, mod) == 1:
                    d = invmod(e, mod)
                    m_dec = pow(r["c"], d, r["n"])
                    decryptable += 1
                    break
            m_ver = pow(r["c"], e, r["n"])
            rec = dict(r)
            rec["dec"] = m_dec
            rec["ver"] = m_ver
            dec_records.append(rec)
            ver_records.append(rec)

        for order_name, ordered_base in orders.items():
            idx_to_rec = {r["idx"]: r for r in dec_records}
            ordered = [idx_to_rec[r["idx"]] for r in ordered_base]
            for field in ["dec", "ver"]:
                vals = [r[field] for r in ordered if r[field] is not None]
                if len(vals) != len(rows):
                    continue
                streams = {
                    "low8": bytes(v & 0xff for v in vals),
                    "low7": bytes(v & 0x7f for v in vals),
                    "mod95": bytes(32 + (v % 95) for v in vals),
                    "mincat": b"".join(int_to_min_bytes(v) for v in vals),
                    "fixed8_be": b"".join((v & ((1 << 64) - 1)).to_bytes(8, "big") for v in vals),
                    "fixed8_le": b"".join((v & ((1 << 64) - 1)).to_bytes(8, "little") for v in vals),
                }
                for enc, blob in streams.items():
                    scan_blob(f"e={e}:{field}:{order_name}:{enc}", blob, hits)
            if order_name == "file":
                vals = [r["dec"] for r in ordered if r["dec"] is not None]
                if len(vals) == len(rows):
                    previews = {
                        "low8": bytes(v & 0xff for v in vals),
                        "mod95": bytes(32 + (v % 95) for v in vals),
                    }
                    summaries.append((e, decryptable, previews))

    print("EPORT10_HITS", len(hits))
    for label, hit in hits[:50]:
        print("EPORT10_HIT", label, repr(hit[:180]))
    print("EPORT10_PREVIEWS")
    for e, decryptable, previews in summaries:
        print("EPORT10_PREVIEW", e, "decryptable", decryptable, "low8", printable_preview(previews["low8"]), "mod95", printable_preview(previews["mod95"]))


if __name__ == "__main__":
    main()
