#!/usr/bin/env python3
import ast
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_order_invariant_decode_report.txt"
OUTDIR = HERE / "order_invariant_hits"


def factor_small(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def multiplicative_order(a, p, factors_pm1):
    if math.gcd(a, p) != 1:
        return 0
    order = p - 1
    for r, exp in factors_pm1.items():
        for _ in range(exp):
            if order % r == 0 and pow(a, order // r, p) == 1:
                order //= r
            else:
                break
    return order


def v2(n):
    if n == 0:
        return 0
    c = 0
    while n % 2 == 0:
        c += 1
        n //= 2
    return c


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    factor_cache = {}
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        fp = factor_cache.setdefault(p - 1, factor_small(p - 1))
        fq = factor_cache.setdefault(q - 1, factor_small(q - 1))
        op = multiplicative_order(c % p, p, fp)
        oq = multiplicative_order(c % q, q, fq)
        cp = (p - 1) // op if op else 0
        cq = (q - 1) // oq if oq else 0
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "ord_p": op, "ord_q": oq,
            "cof_p": cp, "cof_q": cq,
            "ord_gcd": math.gcd(op, oq), "ord_lcm_low": (op * oq // math.gcd(op, oq)) & ((1 << 64) - 1),
            "cof_xor": cp ^ cq, "ord_xor": op ^ oq,
            "v2_ord_p": v2(op), "v2_ord_q": v2(oq),
            "v2_cof_p": v2(cp), "v2_cof_q": v2(cq),
            "is_prim_p": 1 if op == p - 1 else 0,
            "is_prim_q": 1 if oq == q - 1 else 0,
            "num_fac_pm1": len(fp), "num_fac_qm1": len(fq),
            "max_fac_pm1": max(fp), "max_fac_qm1": max(fq),
        })
    return rows


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        v = 0
        if msb:
            for b in bits[i:i+8]:
                v = (v << 1) | b
        else:
            for j, b in enumerate(bits[i:i+8]):
                v |= b << j
        out.append(v)
    return bytes(out)


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    return sum(32 <= b <= 126 for b in blob) / len(blob) + 0.3 * sum(b in useful for b in blob) / len(blob)


def emit(records, hits, label, blob):
    rec = (score(blob), label, printable(blob), blob[:160].hex())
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
        "sort_ord_p": sorted(rows, key=lambda r: r["ord_p"]),
        "sort_ord_q": sorted(rows, key=lambda r: r["ord_q"]),
        "sort_cof_p": sorted(rows, key=lambda r: r["cof_p"]),
        "sort_cof_q": sorted(rows, key=lambda r: r["cof_q"]),
    }
    fields = [
        "ord_p", "ord_q", "cof_p", "cof_q", "ord_gcd", "ord_lcm_low",
        "cof_xor", "ord_xor", "v2_ord_p", "v2_ord_q", "v2_cof_p",
        "v2_cof_q", "is_prim_p", "is_prim_q", "num_fac_pm1",
        "num_fac_qm1", "max_fac_pm1", "max_fac_qm1",
    ]
    records, hits = [], []
    for oname, ordered in orders.items():
        for field in fields:
            vals = [r[field] for r in ordered]
            emit(records, hits, f"{oname}:{field}:low8", bytes(v & 0xff for v in vals))
            emit(records, hits, f"{oname}:{field}:low16be", b"".join((v & 0xffff).to_bytes(2, "big") for v in vals))
            for bit in range(0, min(32, max(v.bit_length() for v in vals) + 1)):
                bits = [(v >> bit) & 1 for v in vals]
                for inv in (False, True):
                    bb = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb=True", bits_to_bytes(bb[off:], True))
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb=False", bits_to_bytes(bb[off:], False))
    records.sort(reverse=True)
    lines = [f"rows={len(rows)}", f"tested={len(records)}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    lines += ["", "TOP:"]
    for rec in records[:150]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested={len(records)} hits={len(hits)}")
    for rec in hits[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
