#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_normalized_ratio_decode_report.txt"
OUTDIR = HERE / "ratio_candidates"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({
            "i": i,
            "c": c,
            "n": n,
            "p": p,
            "q": q,
            "cp": c % p,
            "cq": c % q,
            "diff": q - p,
            "sum": p + q,
        })
    return rows


def qbyte(num, den, scale=256):
    if den <= 0:
        return 0
    v = (num * scale) // den
    return min(scale - 1, max(0, v))


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    usable = len(bits) - len(bits) % 8
    for i in range(0, usable, 8):
        group = bits[i:i + 8]
        v = 0
        if msb:
            for b in group:
                v = (v << 1) | b
        else:
            for j, b in enumerate(group):
                v |= b << j
        out.append(v)
    return bytes(out)


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    printable_count = sum(32 <= b <= 126 or b in (9, 10, 13) for b in blob)
    useful_count = sum(b in useful for b in blob)
    return printable_count / len(blob) + 0.25 * useful_count / len(blob)


def emit_blob(records, hits, label, blob):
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
        "sort_cp": sorted(rows, key=lambda r: r["cp"]),
        "sort_cq": sorted(rows, key=lambda r: r["cq"]),
        "sort_ratio_cn": sorted(rows, key=lambda r: r["c"] / r["n"]),
        "sort_ratio_cp": sorted(rows, key=lambda r: r["cp"] / r["p"]),
        "sort_ratio_cq": sorted(rows, key=lambda r: r["cq"] / r["q"]),
    }
    ratio_specs = {
        "c_over_n": lambda r, scale: qbyte(r["c"], r["n"], scale),
        "n_minus_c_over_n": lambda r, scale: qbyte(r["n"] - r["c"], r["n"], scale),
        "cp_over_p": lambda r, scale: qbyte(r["cp"], r["p"], scale),
        "cq_over_q": lambda r, scale: qbyte(r["cq"], r["q"], scale),
        "p_over_q": lambda r, scale: qbyte(r["p"], r["q"], scale),
        "diff_over_q": lambda r, scale: qbyte(r["diff"], r["q"], scale),
        "sum_mod_n_over_n": lambda r, scale: qbyte(r["sum"] % r["n"], r["n"], scale),
    }
    records = []
    hits = []
    for oname, ordered in orders.items():
        for rname, fn in ratio_specs.items():
            vals8 = [fn(r, 256) for r in ordered]
            vals16 = [fn(r, 65536) for r in ordered]
            emit_blob(records, hits, f"{oname}:{rname}:q8_direct", bytes(vals8))
            emit_blob(records, hits, f"{oname}:{rname}:q8_direct_revbytes", bytes(reversed(vals8)))
            emit_blob(records, hits, f"{oname}:{rname}:q16_be", b"".join(v.to_bytes(2, "big") for v in vals16))
            emit_blob(records, hits, f"{oname}:{rname}:q16_le", b"".join(v.to_bytes(2, "little") for v in vals16))
            # Two 4-bit quantiles per byte.
            vals4 = [fn(r, 16) for r in ordered]
            for offset in (0, 1):
                out = bytearray()
                for i in range(offset, len(vals4) - 1, 2):
                    out.append((vals4[i] << 4) | vals4[i + 1])
                emit_blob(records, hits, f"{oname}:{rname}:q4_pairs:off={offset}:hi_lo", bytes(out))
                out = bytearray()
                for i in range(offset, len(vals4) - 1, 2):
                    out.append(vals4[i] | (vals4[i + 1] << 4))
                emit_blob(records, hits, f"{oname}:{rname}:q4_pairs:off={offset}:lo_hi", bytes(out))
            # Bit planes of normalized quantile bytes; this catches threshold encodings.
            for bit in range(8):
                base_bits = [(v >> bit) & 1 for v in vals8]
                for inv in (False, True):
                    bits = [b ^ int(inv) for b in base_bits]
                    for off in range(8):
                        for msb in (True, False):
                            emit_blob(records, hits, f"{oname}:{rname}:q8_bit{bit}:inv={inv}:off={off}:msb={msb}", bits_to_bytes(bits[off:], msb=msb))
            # 7-bit direct quantiles pack to 112 bytes exactly.
            vals7 = [fn(r, 128) for r in ordered]
            bits = []
            for v in vals7:
                bits.extend((v >> k) & 1 for k in range(6, -1, -1))
            for off in range(8):
                emit_blob(records, hits, f"{oname}:{rname}:q7_stream:off={off}:msb=True", bits_to_bytes(bits[off:], msb=True))
                emit_blob(records, hits, f"{oname}:{rname}:q7_stream:off={off}:msb=False", bits_to_bytes(bits[off:], msb=False))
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
    for rec in records[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
