#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_residue_distance_probe_report.txt"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        cp, cq = c % p, c % q
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "cp": cp, "cq": cq, "p_cp": p - cp, "q_cq": q - cq,
            "min_cp": min(cp, p - cp), "min_cq": min(cq, q - cq),
            "sum_min": min(cp, p - cp) + min(cq, q - cq),
            "xor_min": min(cp, p - cp) ^ min(cq, q - cq),
        })
    return rows


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    return (
        sum(32 <= b <= 126 or b in (9, 10, 13) for b in blob) / len(blob)
        + 0.3 * sum(b in useful for b in blob) / len(blob)
    )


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


def emit(records, hits, label, blob):
    rec = (score(blob), label, printable(blob), blob[:120].hex())
    records.append(rec)
    if re.search(rb"(?i)NHNC\{", blob) or b"flag" in blob.lower():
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
        "sort_min_cp": sorted(rows, key=lambda r: r["min_cp"]),
        "sort_min_cq": sorted(rows, key=lambda r: r["min_cq"]),
        "sort_sum_min": sorted(rows, key=lambda r: r["sum_min"]),
    }
    fields = ["cp", "cq", "p_cp", "q_cq", "min_cp", "min_cq", "sum_min", "xor_min"]
    records, hits = [], []
    for oname, ordered in orders.items():
        for field in fields:
            vals = [r[field] for r in ordered]
            # Small-distance byte: only emit a character when the residue/complement
            # is genuinely tiny; otherwise dot. This differs from raw low-byte scans.
            for limit in (128, 256, 512, 1024, 4096, 65536):
                blob = bytes((v if 0 <= v < 256 else ord(".")) if v < limit else ord(".") for v in vals)
                emit(records, hits, f"{oname}:{field}:tiny_under_{limit}", blob)
            # Magnitude buckets as bits/nibbles.
            for threshold in (2**8, 2**12, 2**16, 2**20, 2**24, 2**28, 2**32):
                bits = [1 if v < threshold else 0 for v in vals]
                for inv in (False, True):
                    bb = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        emit(records, hits, f"{oname}:{field}:lt_{threshold}:inv={inv}:off={off}:msb=True", bits_to_bytes(bb[off:], True))
                        emit(records, hits, f"{oname}:{field}:lt_{threshold}:inv={inv}:off={off}:msb=False", bits_to_bytes(bb[off:], False))
            # Log2 magnitude bytes can encode coarse distances.
            logs = [min(255, v.bit_length()) for v in vals]
            emit(records, hits, f"{oname}:{field}:bit_length_bytes", bytes(logs))
            # Differences of sorted small distances.
            deltas = [0] + [abs(vals[i] - vals[i - 1]) for i in range(1, len(vals))]
            emit(records, hits, f"{oname}:{field}:delta_low_byte", bytes(d & 0xff for d in deltas))
    records.sort(reverse=True)
    lines = [f"rows={len(rows)}", f"tested={len(records)}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    lines.append("")
    lines.append("TOP:")
    for rec in records[:120]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested={len(records)} hits={len(hits)}")
    for rec in hits[:20]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))
    print("TOP")
    for rec in records[:25]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
