#!/usr/bin/env python3
import ast
import gzip
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import zlib
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
OUT = HERE / "candidates"
REPORT = HERE / "container_sweep_report.txt"
MAX_KEEP_CANDIDATES = 3000


def is_probable_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n - 1)
        x = rng.randrange(2, n - 1)
        y = x
        d = 1
        for _ in range(20000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
            if d != 1:
                break
        if 1 < d < n:
            return d


def factor(n, out):
    if n == 1:
        return
    if is_probable_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def int_bytes(v, width, endian):
    if v < 0:
        return b""
    if width == "min":
        size = max(1, (v.bit_length() + 7) // 8)
    else:
        size = width
    if v >= (1 << (8 * size)):
        return b""
    return v.to_bytes(size, endian)


def printable_ratio(blob):
    if not blob:
        return 0.0
    good = sum((32 <= b <= 126) or b in (9, 10, 13) for b in blob)
    return good / len(blob)


def printable_preview(blob, limit=160):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def entropy(blob):
    if not blob:
        return 0.0
    counts = Counter(blob)
    total = len(blob)
    return -sum((c / total) * math.log2(c / total) for c in counts.values())


MAGICS = {
    "DER_SEQ_30_82": b"\x30\x82",
    "DER_SEQ_30_81": b"\x30\x81",
    "DER_SEQ_SHORT": b"\x30",
    "PEM": b"-----BEGIN",
    "GZIP": b"\x1f\x8b",
    "ZLIB_789c": b"\x78\x9c",
    "ZLIB_7801": b"\x78\x01",
    "ZLIB_78da": b"\x78\xda",
    "PNG": b"\x89PNG\r\n\x1a\n",
    "PDF": b"%PDF",
    "ZIP": b"PK\x03\x04",
    "SQLITE": b"SQLite format 3",
}


def run_cmd(args, timeout=8):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)
    except Exception as exc:
        return f"ERROR: {exc}"
    return p.stdout.decode("utf-8", "replace").strip()


def try_decompress(name, blob):
    hits = []
    attempts = [
        ("zlib", lambda b: zlib.decompress(b)),
        ("gzip", lambda b: gzip.decompress(b)),
        ("wbits15", lambda b: zlib.decompress(b, 15)),
        ("wbits31", lambda b: zlib.decompress(b, 31)),
        ("rawdeflate", lambda b: zlib.decompress(b, -15)),
    ]
    for label, func in attempts:
        try:
            dec = func(blob)
        except Exception:
            continue
        hits.append((label, dec))
        (OUT / f"{name}.decompressed.{label}.bin").write_bytes(dec)
    return hits


def protobufish_score(blob):
    # Lightweight heuristic: small field tags, valid varints, not proof of protobuf.
    i = 0
    fields = 0
    while i < len(blob) and fields < 200:
        tag = blob[i]
        i += 1
        field_no = tag >> 3
        wire = tag & 7
        if field_no == 0 or wire not in (0, 1, 2, 5):
            break
        if wire == 0:
            for _ in range(10):
                if i >= len(blob):
                    return fields
                b = blob[i]
                i += 1
                if not (b & 0x80):
                    break
            else:
                break
        elif wire == 1:
            i += 8
        elif wire == 2:
            length = 0
            shift = 0
            for _ in range(10):
                if i >= len(blob):
                    return fields
                b = blob[i]
                i += 1
                length |= (b & 0x7f) << shift
                if not (b & 0x80):
                    break
                shift += 7
            if length > len(blob) - i:
                break
            i += length
        elif wire == 5:
            i += 4
        if i > len(blob):
            break
        fields += 1
    return fields


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for idx, (c, n) in enumerate(pairs):
        fs = []
        factor(n, fs)
        fs.sort()
        if len(fs) != 2:
            raise ValueError((idx, n, fs))
        p, q = fs
        rows.append({"i": idx, "c": c, "n": n, "p": p, "q": q})
    return rows


def row_values(row):
    c, n, p, q = row["c"], row["n"], row["p"], row["q"]
    vals = {
        "n": n,
        "c": c,
        "p": p,
        "q": q,
        "cmodp": c % p,
        "cmodq": c % q,
        "n_minus_c": n - c,
        "c_xor_n": c ^ n,
        "p_plus_q": p + q,
        "q_minus_p": q - p,
    }
    return vals


def make_candidates(rows):
    candidates = {}
    orderings = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
    }
    quantity_names = list(row_values(rows[0]).keys())

    for order_name, ordered in orderings.items():
        for qname in quantity_names:
            vals = [row_values(r)[qname] for r in ordered]
            for endian in ("big", "little"):
                for width in (8, 4, "min"):
                    blob = b"".join(int_bytes(v, width, endian) for v in vals)
                    if blob:
                        candidates[f"{order_name}.{qname}.{width}.{endian}"] = blob
                candidates[f"{order_name}.{qname}.low1.{endian}"] = bytes(v & 0xff for v in vals)
                candidates[f"{order_name}.{qname}.low2.{endian}"] = b"".join((v & 0xffff).to_bytes(2, endian) for v in vals)
                candidates[f"{order_name}.{qname}.low3.{endian}"] = b"".join((v & 0xffffff).to_bytes(3, endian) for v in vals)
        for endian in ("big", "little"):
            for width in (4, "min"):
                blob = b"".join(int_bytes(r["p"], width, endian) + int_bytes(r["q"], width, endian) for r in ordered)
                candidates[f"{order_name}.p_q.{width}.{endian}"] = blob
                blob = b"".join(int_bytes(r["q"], width, endian) + int_bytes(r["p"], width, endian) for r in ordered)
                candidates[f"{order_name}.q_p.{width}.{endian}"] = blob

    # 7-bit packing: consumes existing low seven bits only, in both bit-endian interpretations.
    for order_name, ordered in orderings.items():
        for qname in quantity_names:
            vals = [row_values(r)[qname] & 0x7f for r in ordered]
            raw7 = bytes(vals)
            candidates[f"{order_name}.{qname}.low7_as_bytes"] = raw7
            for bit_order in ("msb", "lsb"):
                bits = []
                for v in vals:
                    if bit_order == "msb":
                        bits.extend((v >> shift) & 1 for shift in range(6, -1, -1))
                    else:
                        bits.extend((v >> shift) & 1 for shift in range(7))
                out = bytearray()
                for i in range(0, len(bits) - len(bits) % 8, 8):
                    b = 0
                    for bit in bits[i:i + 8]:
                        b = (b << 1) | bit
                    out.append(b)
                candidates[f"{order_name}.{qname}.pack7.{bit_order}"] = bytes(out)

    # Group recombination: low k bytes from 3 or 4 consecutive entries, no arithmetic signal.
    for order_name, ordered in orderings.items():
        for qname in quantity_names:
            vals = [row_values(r)[qname] for r in ordered]
            for group in (3, 4, 7, 8):
                for endian in ("big", "little"):
                    chunks = []
                    for i in range(0, len(vals) - len(vals) % group, group):
                        acc = 0
                        group_vals = vals[i:i + group]
                        if endian == "big":
                            iterable = group_vals
                        else:
                            iterable = reversed(group_vals)
                        for v in iterable:
                            acc = (acc << 8) | (v & 0xff)
                        chunks.append(acc.to_bytes(group, "big"))
                    candidates[f"{order_name}.{qname}.lowbyte_group{group}.{endian}"] = b"".join(chunks)

    return candidates


def analyze_candidate(name, blob, write_file):
    result = {
        "name": name,
        "len": len(blob),
        "entropy": round(entropy(blob), 4),
        "printable": round(printable_ratio(blob), 4),
        "preview": printable_preview(blob),
        "magic_start": [],
        "magic_offsets": [],
        "flag_offsets": [],
        "protobufish_fields": protobufish_score(blob[:512]),
    }
    upper_blob = blob.upper()
    for needle in (b"NHNC{", b"nhnc{", b"-----BEGIN", b"chal2", b"chal3", b"certificate", b"flag"):
        start = 0
        while True:
            pos = upper_blob.find(needle.upper(), start)
            if pos < 0:
                break
            result["flag_offsets"].append([needle.decode("latin1", "replace"), pos, printable_preview(blob[pos:pos + 180], 180)])
            start = pos + 1
    for label, magic in MAGICS.items():
        if blob.startswith(magic):
            result["magic_start"].append(label)
        pos = blob.find(magic)
        if pos >= 0:
            result["magic_offsets"].append([label, pos])

    path = OUT / f"{name}.bin"
    if write_file:
        path.write_bytes(blob)
        if shutil.which("file"):
            result["file"] = run_cmd(["file", "-b", str(path)])
        if blob[:1] == b"\x30" or any(m[0].startswith("DER") and m[1] < 8 for m in result["magic_offsets"]):
            result["asn1parse"] = run_cmd(["openssl", "asn1parse", "-inform", "DER", "-in", str(path)], timeout=8)
            result["x509"] = run_cmd(["openssl", "x509", "-inform", "DER", "-in", str(path), "-noout", "-text"], timeout=8)
    dec_hits = try_decompress(name, blob) if write_file else []
    if dec_hits:
        result["decompress"] = []
        for label, dec in dec_hits:
            result["decompress"].append({
                "kind": label,
                "len": len(dec),
                "printable": round(printable_ratio(dec), 4),
                "preview": printable_preview(dec, 240),
                "flag": re.findall(rb"(?i)nhnc\{[^}]{0,200}\}", dec).decode() if False else "",
            })
    return result


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*"):
        if old.is_file():
            old.unlink()
    rows = load_rows()
    candidates = make_candidates(rows)
    print(f"rows={len(rows)} candidates={len(candidates)}", flush=True)

    interesting = []
    all_summaries = []
    ranked_printable = []
    for idx, (name, blob) in enumerate(candidates.items()):
        # Keep all small/standard candidate files, plus promising larger ones.
        pre = {
            "magic": any(blob.startswith(m) or blob.find(m) >= 0 for m in MAGICS.values()),
            "flag": re.search(rb"(?i)(nhnc\{|chal[23]|-----BEGIN|certificate|flag)", blob) is not None,
            "printable": printable_ratio(blob),
        }
        write_file = idx < MAX_KEEP_CANDIDATES or pre["magic"] or pre["flag"] or pre["printable"] > 0.82
        res = analyze_candidate(name, blob, write_file)
        all_summaries.append(res)
        ranked_printable.append((res["printable"], res["entropy"], res["len"], name, res["preview"]))
        if res["magic_start"] or res["magic_offsets"] or res["flag_offsets"] or res.get("decompress") or res.get("asn1parse", "").find("ERROR") == -1 and "asn1parse" in res:
            interesting.append(res)

    ranked_printable.sort(reverse=True)
    report = []
    report.append(f"rows: {len(rows)}")
    report.append(f"candidates: {len(candidates)}")
    report.append("")
    report.append("top printable candidates:")
    for item in ranked_printable[:80]:
        report.append(json.dumps({"printable": item[0], "entropy": item[1], "len": item[2], "name": item[3], "preview": item[4]}, ensure_ascii=False))
    report.append("")
    report.append("interesting magic/decompress/asn1/flag candidates:")
    if interesting:
        for res in interesting:
            report.append(json.dumps(res, ensure_ascii=False))
    else:
        report.append("(none)")
    REPORT.write_text("\n".join(report) + "\n")
    (HERE / "container_sweep_summary.json").write_text(json.dumps({
        "rows": len(rows),
        "candidate_count": len(candidates),
        "interesting_count": len(interesting),
        "top_printable": ranked_printable[:80],
        "interesting": interesting,
    }, indent=2, ensure_ascii=False))
    print(f"wrote {REPORT}")
    print(f"interesting={len(interesting)}")
    for res in interesting[:20]:
        print(json.dumps(res, ensure_ascii=False)[:1000])


if __name__ == "__main__":
    raise SystemExit(main())
