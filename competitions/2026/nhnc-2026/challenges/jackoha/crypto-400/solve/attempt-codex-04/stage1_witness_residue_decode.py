#!/usr/bin/env python3
import ast
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_witness_residue_decode_report.txt"
OUTDIR = HERE / "witness_residue_hits"


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        raise ValueError("n must be positive odd")
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        fermat_n = pow(c, n - 1, n)
        euler_n = pow(c, (n - 1) // 2, n)
        jp = jacobi(c, n)
        expected = 1 if jp == 1 else n - 1
        gp_minus = math.gcd(fermat_n - 1, n)
        gp_plus = math.gcd(fermat_n + 1, n)
        ge_minus = math.gcd(euler_n - expected, n)
        ge_plus = math.gcd(euler_n + expected, n)
        # The factor-side view of c^(n-1): exponents reduce to q-1 and p-1.
        fn_p = pow(c % p, q - 1, p)
        fn_q = pow(c % q, p - 1, q)
        en_p = euler_n % p
        en_q = euler_n % q
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "fermat_low": fermat_n,
            "fermat_p": fn_p,
            "fermat_q": fn_q,
            "fermat_p_dist1": min((fn_p - 1) % p, (1 - fn_p) % p),
            "fermat_q_dist1": min((fn_q - 1) % q, (1 - fn_q) % q),
            "euler_low": euler_n,
            "euler_p": en_p,
            "euler_q": en_q,
            "euler_p_dist1": min((en_p - 1) % p, (1 - en_p) % p),
            "euler_q_dist1": min((en_q - 1) % q, (1 - en_q) % q),
            "euler_p_distm1": min((en_p + 1) % p, (-1 - en_p) % p),
            "euler_q_distm1": min((en_q + 1) % q, (-1 - en_q) % q),
            "g_fermat_minus": gp_minus,
            "g_fermat_plus": gp_plus,
            "g_euler_minus": ge_minus,
            "g_euler_plus": ge_plus,
            "g_class": (0 if gp_minus == 1 else 1 if gp_minus == p else 2 if gp_minus == q else 3 if gp_minus == n else 4),
            "jacobi_sign": 1 if jp == 1 else 0,
            "fermat_xor": fn_p ^ fn_q,
            "euler_xor": en_p ^ en_q,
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
        "sort_fermat_p": sorted(rows, key=lambda r: r["fermat_p"]),
        "sort_fermat_q": sorted(rows, key=lambda r: r["fermat_q"]),
        "sort_euler_p": sorted(rows, key=lambda r: r["euler_p"]),
        "sort_euler_q": sorted(rows, key=lambda r: r["euler_q"]),
    }
    fields = [
        "fermat_low", "fermat_p", "fermat_q", "fermat_p_dist1", "fermat_q_dist1",
        "euler_low", "euler_p", "euler_q", "euler_p_dist1", "euler_q_dist1",
        "euler_p_distm1", "euler_q_distm1", "g_fermat_minus", "g_fermat_plus",
        "g_euler_minus", "g_euler_plus", "g_class", "jacobi_sign",
        "fermat_xor", "euler_xor",
    ]
    records, hits = [], []
    for oname, ordered in orders.items():
        for field in fields:
            vals = [r[field] for r in ordered]
            emit(records, hits, f"{oname}:{field}:low8", bytes(v & 0xff for v in vals))
            emit(records, hits, f"{oname}:{field}:low16be", b"".join((v & 0xffff).to_bytes(2, "big") for v in vals))
            emit(records, hits, f"{oname}:{field}:delta_low8", bytes((vals[i + 1] - vals[i]) & 0xff for i in range(len(vals) - 1)))
            for byte in range(1, 8):
                emit(records, hits, f"{oname}:{field}:byte{byte}", bytes((v >> (8 * byte)) & 0xff for v in vals))
            max_bit = min(40, max(v.bit_length() for v in vals) + 1)
            for bit in range(max_bit):
                bits = [(v >> bit) & 1 for v in vals]
                for inv in (False, True):
                    bb = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb", bits_to_bytes(bb[off:], True))
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:lsb", bits_to_bytes(bb[off:], False))
    records.sort(reverse=True)
    class_counts = {}
    for name in ("g_fermat_minus", "g_fermat_plus", "g_euler_minus", "g_euler_plus", "g_class", "jacobi_sign"):
        counts = {}
        for r in rows:
            counts[str(r[name])] = counts.get(str(r[name]), 0) + 1
        class_counts[name] = counts
    lines = [
        f"rows={len(rows)}",
        f"tested={len(records)}",
        f"hits={len(hits)}",
        "class_counts=" + json.dumps(class_counts, sort_keys=True),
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
    print("class_counts=" + json.dumps(class_counts, sort_keys=True))
    for rec in hits[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
