#!/usr/bin/env python3
import ast
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_variable_exponent_byte_probe_report.txt"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "phi": (p - 1) * (q - 1)})
    return rows


def main():
    rows = load_rows()
    decrypt_exponents = sorted(set(
        list(range(2, 257)) +
        list(range(257, 5000, 2)) +
        [17, 257, 65537]
    ))
    direct_exponents = sorted(set(
        list(range(2, 513)) +
        list(range(513, 5000, 16)) +
        [65537]
    ))
    flag_alphabet = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    short_messages = set(flag_alphabet)
    # Also check two-byte chunks from common flag prefix material as integers.
    for s in [b"NH", b"HN", b"NC", b"C{", b"{}"]:
        short_messages.add(int.from_bytes(s, "big"))
        short_messages.add(int.from_bytes(s, "little"))
    per_row_hits = []
    exponent_counts = Counter()
    msg_counts = Counter()
    for r in rows:
        hits = []
        for e in direct_exponents:
            for m in short_messages:
                if pow(m, e, r["n"]) == r["c"]:
                    hits.append((m, e))
                    exponent_counts[e] += 1
                    msg_counts[m] += 1
        if hits:
            per_row_hits.append((r["i"], hits[:20]))

    # Inverse direction: maybe c is a small plaintext after decrypting with a per-row
    # public exponent that is coprime to phi. This catches variable e where m is tiny.
    decrypt_hits = []
    for r in rows:
        local = []
        for e in decrypt_exponents:
            if e < 3 or math.gcd(e, r["phi"]) != 1:
                continue
            d = pow(e, -1, r["phi"])
            m = pow(r["c"], d, r["n"])
            if m in short_messages:
                local.append((m, e))
        if local:
            decrypt_hits.append((r["i"], local[:20]))

    # If a single variable-exponent hit exists for many consecutive rows, render
    # the lowest-byte choices as a rough stream.
    rough = bytearray()
    for i in range(len(rows)):
        found = [h for idx, hs in per_row_hits if idx == i for h in hs if 0 <= h[0] < 256]
        rough.append(found[0][0] if found else ord("."))

    lines = []
    lines.append(f"rows={len(rows)}")
    lines.append(f"direct_exponents={len(direct_exponents)}")
    lines.append(f"decrypt_exponents={len(decrypt_exponents)}")
    lines.append(f"direct_rows_with_hits={len(per_row_hits)}")
    lines.append(f"decrypt_rows_with_small_m={len(decrypt_hits)}")
    lines.append("top_exponents=" + repr(exponent_counts.most_common(30)))
    lines.append("top_messages=" + repr([(m, c, chr(m) if 32 <= m <= 126 else ".") for m, c in msg_counts.most_common(30)]))
    lines.append("rough_direct_byte_stream=" + "".join(chr(b) if 32 <= b <= 126 else "." for b in rough[:200]))
    lines.append("")
    lines.append("DIRECT_HITS:")
    for idx, hits in per_row_hits[:200]:
        lines.append(json.dumps({"i": idx, "hits": hits}))
    lines.append("")
    lines.append("DECRYPT_SMALL_HITS:")
    for idx, hits in decrypt_hits[:200]:
        lines.append(json.dumps({"i": idx, "hits": hits}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print("\n".join(lines[:8]))


if __name__ == "__main__":
    raise SystemExit(main())
