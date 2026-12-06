#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_crt_basis_decode_report.txt"
OUTDIR = HERE / "crt_basis_hits"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        a = (c * pow(p, -1, q)) % q
        b = (c * pow(q, -1, p)) % p
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "a": a, "b": b,
            "qa": q - a, "pb": p - b,
            "min_a": min(a, q - a), "min_b": min(b, p - b),
            "a_xor_b": a ^ b, "a_add_b": a + b, "a_sub_b": a - b,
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


def qbyte(num, den, scale):
    if den <= 0:
        return 0
    return max(0, min(scale - 1, (num * scale) // den))


def main():
    rows = load_rows()
    OUTDIR.mkdir(exist_ok=True)
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_a": sorted(rows, key=lambda r: r["a"]),
        "sort_b": sorted(rows, key=lambda r: r["b"]),
        "sort_min_a": sorted(rows, key=lambda r: r["min_a"]),
        "sort_min_b": sorted(rows, key=lambda r: r["min_b"]),
        "sort_a_xor_b": sorted(rows, key=lambda r: r["a_xor_b"]),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
    }
    fields = ["a", "b", "qa", "pb", "min_a", "min_b", "a_xor_b", "a_add_b", "a_sub_b"]
    records, hits = [], []
    for oname, ordered in orders.items():
        for field in fields:
            vals = [r[field] for r in ordered]
            emit(records, hits, f"{oname}:{field}:low8", bytes(v & 0xff for v in vals))
            emit(records, hits, f"{oname}:{field}:low16be", b"".join((v & 0xffff).to_bytes(2, "big") for v in vals))
            emit(records, hits, f"{oname}:{field}:low16le", b"".join((v & 0xffff).to_bytes(2, "little") for v in vals))
            for byte in range(4):
                emit(records, hits, f"{oname}:{field}:byte{byte}", bytes((v >> (8 * byte)) & 0xff for v in vals))
            for bit in range(32):
                bits = [(v >> bit) & 1 for v in vals]
                for inv in (False, True):
                    bb = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb=True", bits_to_bytes(bb[off:], True))
                        emit(records, hits, f"{oname}:{field}:bit{bit}:inv={inv}:off={off}:msb=False", bits_to_bytes(bb[off:], False))
            # Quantize coefficient relative to its natural modulus.
            if field in ("a", "qa", "min_a"):
                dens = [r["q"] for r in ordered]
            elif field in ("b", "pb", "min_b"):
                dens = [r["p"] for r in ordered]
            else:
                dens = [max(r["p"], r["q"]) for r in ordered]
            q8 = [qbyte(abs(v), d, 256) for v, d in zip(vals, dens)]
            emit(records, hits, f"{oname}:{field}:q8", bytes(q8))
            q4 = [qbyte(abs(v), d, 16) for v, d in zip(vals, dens)]
            for off in (0, 1):
                emit(records, hits, f"{oname}:{field}:q4pair:off={off}:hi_lo", bytes((q4[i] << 4) | q4[i+1] for i in range(off, len(q4)-1, 2)))
                emit(records, hits, f"{oname}:{field}:q4pair:off={off}:lo_hi", bytes(q4[i] | (q4[i+1] << 4) for i in range(off, len(q4)-1, 2)))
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
