#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_prime_gap_decode_report.txt"
OUTDIR = HERE / "prime_gap_hits"


def is_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # Deterministic for 32-bit inputs.
    for a in (2, 3, 5, 7):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prev_prime(n):
    x = n - 1
    if x % 2 == 0:
        x -= 1
    while x >= 2 and not is_prime(x):
        x -= 2
    return x


def next_prime(n):
    x = n + 1
    if x % 2 == 0:
        x += 1
    while not is_prime(x):
        x += 2
    return x


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        pp, np = prev_prime(p), next_prime(p)
        pq, nq = prev_prime(q), next_prime(q)
        gp_prev, gp_next = p - pp, np - p
        gq_prev, gq_next = q - pq, nq - q
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "gp_prev": gp_prev, "gp_next": gp_next,
            "gq_prev": gq_prev, "gq_next": gq_next,
            "gp_sum": gp_prev + gp_next,
            "gq_sum": gq_prev + gq_next,
            "gprev_xor": gp_prev ^ gq_prev,
            "gnext_xor": gp_next ^ gq_next,
            "gprev_diff": abs(gp_prev - gq_prev),
            "gnext_diff": abs(gp_next - gq_next),
            "gap_pair_rank": (gp_prev < gq_prev) | ((gp_next < gq_next) << 1),
        })
    return rows


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        v = 0
        if msb:
            for b in bits[i:i + 8]:
                v = (v << 1) | b
        else:
            for j, b in enumerate(bits[i:i + 8]):
                v |= b << j
        out.append(v)
    return bytes(out)


def pack_low7(vals):
    bits = []
    for v in vals:
        for b in range(6, -1, -1):
            bits.append((v >> b) & 1)
    return bits_to_bytes(bits, True)


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    return sum(32 <= b <= 126 for b in blob) / len(blob) + 0.35 * sum(b in useful for b in blob) / len(blob)


def emit(records, hits, label, blob):
    rec = (score(blob), label, printable(blob), blob[:200].hex())
    records.append(rec)
    if re.search(rb"(?i)NHNC\{", blob) or b"flag" in blob.lower():
        OUTDIR.mkdir(exist_ok=True)
        (OUTDIR / f"hit_{len(hits):03d}.bin").write_bytes(blob)
        hits.append(rec)


def main():
    rows = load_rows()
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_gp_prev": sorted(rows, key=lambda r: r["gp_prev"]),
        "sort_gq_prev": sorted(rows, key=lambda r: r["gq_prev"]),
        "sort_gp_next": sorted(rows, key=lambda r: r["gp_next"]),
        "sort_gq_next": sorted(rows, key=lambda r: r["gq_next"]),
    }
    fields = [
        "gp_prev", "gp_next", "gq_prev", "gq_next", "gp_sum", "gq_sum",
        "gprev_xor", "gnext_xor", "gprev_diff", "gnext_diff", "gap_pair_rank",
    ]
    records, hits = [], []
    for oname, ordered in orders.items():
        for field in fields:
            vals = [r[field] for r in ordered]
            emit(records, hits, f"{oname}:{field}:raw_byte", bytes(v if 0 <= v <= 255 else 46 for v in vals))
            emit(records, hits, f"{oname}:{field}:mod256", bytes(v & 0xff for v in vals))
            emit(records, hits, f"{oname}:{field}:low7_pack", pack_low7([v & 0x7f for v in vals]))
            emit(records, hits, f"{oname}:{field}:low16be", b"".join((v & 0xffff).to_bytes(2, "big") for v in vals))
            emit(records, hits, f"{oname}:{field}:delta_mod256", bytes((vals[i + 1] - vals[i]) & 0xff for i in range(len(vals) - 1)))
            for bit in range(12):
                bits = [(v >> bit) & 1 for v in vals]
                for inv in (False, True):
                    bb = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb", bits_to_bytes(bb[off:], True))
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:lsb", bits_to_bytes(bb[off:], False))
    records.sort(reverse=True)
    gap_stats = {}
    for field in fields:
        vals = [r[field] for r in rows]
        gap_stats[field] = {
            "min": min(vals), "max": max(vals),
            "lt128": sum(v < 128 for v in vals),
            "lt256": sum(v < 256 for v in vals),
        }
    lines = [
        f"rows={len(rows)}",
        f"tested={len(records)}",
        f"hits={len(hits)}",
        "gap_stats=" + json.dumps(gap_stats, sort_keys=True),
        "",
        "HITS:",
    ]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    lines += ["", "TOP:"]
    for rec in records[:180]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested={len(records)} hits={len(hits)}")
    print("gap_stats=" + json.dumps(gap_stats, sort_keys=True))
    for rec in hits[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
