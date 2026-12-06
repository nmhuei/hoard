#!/usr/bin/env python3
import ast
import json
import math
import random
import re
import shutil
import subprocess
import zlib
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
OUT = HERE / "interleaved_candidates"
REPORT = HERE / "interleaved_container_scan_report.txt"


def is_probable_prime(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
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
        for _ in range(20000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            g = math.gcd(abs(x - y), n)
            if 1 < g < n:
                return g


def factor(n, out):
    if n == 1:
        return
    if is_probable_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def to_bytes(v, width, endian):
    if width == "min":
        size = max(1, (v.bit_length() + 7) // 8)
    else:
        size = width
    if v >= (1 << (8 * size)):
        return b""
    return v.to_bytes(size, endian)


def printable(blob, limit=220):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def pratio(blob):
    return sum((32 <= b <= 126) or b in (9, 10, 13) for b in blob) / len(blob) if blob else 0


def entropy(blob):
    if not blob:
        return 0.0
    c = Counter(blob)
    return -sum((v / len(blob)) * math.log2(v / len(blob)) for v in c.values())


def run(args, timeout=8):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except Exception as exc:
        return 999, f"ERROR: {exc}"


def magic_hits(blob):
    magics = [
        ("DER_3082", b"\x30\x82"),
        ("DER_3081", b"\x30\x81"),
        ("PEM", b"-----BEGIN"),
        ("GZIP", b"\x1f\x8b"),
        ("ZLIB_789c", b"\x78\x9c"),
        ("ZLIB_7801", b"\x78\x01"),
        ("ZLIB_78da", b"\x78\xda"),
        ("PNG", b"\x89PNG\r\n\x1a\n"),
        ("ZIP", b"PK\x03\x04"),
    ]
    hits = []
    for label, needle in magics:
        pos = blob.find(needle)
        while pos >= 0:
            hits.append((label, pos))
            pos = blob.find(needle, pos + 1)
    return hits


def der_total(blob, off):
    if off + 2 > len(blob) or blob[off] != 0x30:
        return None
    b = blob[off + 1]
    if b < 0x80:
        total = 2 + b
    else:
        n = b & 0x7f
        if n == 0 or n > 4 or off + 2 + n > len(blob):
            return None
        total = 2 + n + int.from_bytes(blob[off + 2:off + 2 + n], "big")
    if 64 <= total <= len(blob) - off:
        return total
    return None


def try_decompress(blob, off, label):
    out = []
    for wname, wbits in [("zlib", 15), ("gzip", 31), ("raw", -15)]:
        if label == "GZIP" and wname != "gzip":
            continue
        if label.startswith("ZLIB") and wname == "gzip":
            continue
        try:
            dec = zlib.decompress(blob[off:], wbits)
        except Exception:
            continue
        out.append((wname, dec))
    return out


def load_rows():
    rows = []
    for idx, (c, n) in enumerate(ast.literal_eval(DATA.read_text())):
        fs = []
        factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append({"i": idx, "c": c, "n": n, "p": p, "q": q, "cp": c % p, "cq": c % q, "nc": n - c, "cxn": c ^ n})
    return rows


def build(rows):
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
    }
    tuples = [
        ("c_n", ("c", "n")),
        ("n_c", ("n", "c")),
        ("p_q", ("p", "q")),
        ("q_p", ("q", "p")),
        ("c_n_p_q", ("c", "n", "p", "q")),
        ("n_c_p_q", ("n", "c", "p", "q")),
        ("p_q_c_n", ("p", "q", "c", "n")),
        ("cp_cq", ("cp", "cq")),
        ("cq_cp", ("cq", "cp")),
        ("c_n_cp_cq", ("c", "n", "cp", "cq")),
        ("c_n_nc_cxn", ("c", "n", "nc", "cxn")),
    ]
    for oname, ordered in orders.items():
        for tname, fields in tuples:
            for endian in ("big", "little"):
                for width in (8, 4, "min"):
                    chunks = []
                    for r in ordered:
                        chunks.extend(to_bytes(r[f], width, endian) for f in fields)
                    blob = b"".join(chunks)
                    if blob:
                        yield f"{oname}.{tname}.{width}.{endian}", blob
                for low_width in (1, 2, 3):
                    chunks = []
                    for r in ordered:
                        for f in fields:
                            chunks.append((r[f] & ((1 << (8 * low_width)) - 1)).to_bytes(low_width, endian))
                    yield f"{oname}.{tname}.low{low_width}.{endian}", b"".join(chunks)


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*"):
        if old.is_file():
            old.unlink()
    rows = load_rows()
    positives = []
    top = []
    count = 0
    for name, blob in build(rows):
        count += 1
        path = OUT / f"{name}.bin"
        path.write_bytes(blob)
        fdesc = run(["file", "-b", str(path)], timeout=5)[1] if shutil.which("file") else "file unavailable"
        hits = magic_hits(blob)
        flags = [m.group(0).decode("latin1", "replace") for m in re.finditer(rb"(?i)nhnc\{[^}]{0,220}\}", blob)]
        ascii_terms = []
        for needle in (b"-----BEGIN", b"chal2", b"chal3", b"certificate", b"flag"):
            pos = blob.lower().find(needle.lower())
            if pos >= 0:
                ascii_terms.append((needle.decode(), pos, printable(blob[pos:pos + 300])))
        top.append((pratio(blob), entropy(blob), len(blob), name, fdesc, printable(blob)))
        rec = None
        if hits or flags or ascii_terms or ("data" not in fdesc and "OpenPGP" not in fdesc):
            rec = {"name": name, "len": len(blob), "file": fdesc, "magic": hits[:20], "flags": flags, "ascii_terms": ascii_terms, "preview": printable(blob)}
        for label, off in hits:
            if label.startswith("DER"):
                total = der_total(blob, off)
                if total:
                    carve = OUT / f"{name}.off{off}.der"
                    carve.write_bytes(blob[off:off + total])
                    asn1_rc, asn1 = run(["openssl", "asn1parse", "-inform", "DER", "-in", str(carve)], timeout=5)
                    if asn1_rc == 0 or rec is not None:
                        if rec is None:
                            rec = {"name": name, "len": len(blob), "file": fdesc, "magic": hits[:20], "flags": flags, "ascii_terms": ascii_terms, "preview": printable(blob)}
                        rec.setdefault("der_carves", []).append({"off": off, "total": total, "asn1_rc": asn1_rc, "asn1": asn1[:800]})
            if label in ("GZIP", "ZLIB_789c", "ZLIB_7801", "ZLIB_78da"):
                for wname, dec in try_decompress(blob, off, label):
                    dpath = OUT / f"{name}.off{off}.{wname}.dec"
                    dpath.write_bytes(dec)
                    if len(dec) >= 16 or pratio(dec) > 0.8 or re.search(rb"(?i)nhnc\{", dec):
                        if rec is None:
                            rec = {"name": name, "len": len(blob), "file": fdesc, "magic": hits[:20], "flags": flags, "ascii_terms": ascii_terms, "preview": printable(blob)}
                        rec.setdefault("decompress", []).append({"off": off, "kind": wname, "len": len(dec), "printable": pratio(dec), "preview": printable(dec)})
        if rec:
            positives.append(rec)
    top.sort(reverse=True)
    lines = [f"rows: {len(rows)}", f"candidates: {count}", f"positive_records: {len(positives)}", "", "top printable:"]
    for item in top[:50]:
        lines.append(json.dumps({"printable": item[0], "entropy": item[1], "len": item[2], "name": item[3], "file": item[4], "preview": item[5]}, ensure_ascii=False))
    lines.append("")
    lines.append("positive records:")
    for rec in positives:
        lines.append(json.dumps(rec, ensure_ascii=False))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"candidates={count} positives={len(positives)}")
    for rec in positives[:30]:
        print(json.dumps(rec, ensure_ascii=False)[:1200])


if __name__ == "__main__":
    raise SystemExit(main())
