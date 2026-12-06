#!/usr/bin/env python3
import ast
import base64
import json
import math
import random
import re
import shutil
import subprocess
import zlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
OUT = HERE / "textual_varint_candidates"
REPORT = HERE / "textual_varint_scan_report.txt"


def is_probable_prime(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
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


def varint(v):
    out = bytearray()
    while True:
        b = v & 0x7f
        v >>= 7
        if v:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def zigzag(v):
    return (v << 1) ^ (v >> 63)


def printable(blob, limit=260):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def pratio(blob):
    return sum((32 <= b <= 126) or b in (9, 10, 13) for b in blob) / len(blob) if blob else 0


def run(args, timeout=8):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except Exception as exc:
        return 999, f"ERROR: {exc}"


def try_decompress(blob):
    out = []
    for name, wbits in [("zlib", 15), ("gzip", 31), ("raw", -15)]:
        try:
            dec = zlib.decompress(blob, wbits)
        except Exception:
            continue
        out.append((name, dec))
    return out


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for i, (c, n) in enumerate(pairs):
        fs = []
        factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "cp": c % p, "cq": c % q, "nc": n - c, "cxn": c ^ n})
    return rows


def candidates(rows):
    fields = ["c", "n", "p", "q", "cp", "cq", "nc", "cxn"]
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
    }
    raw_text = DATA.read_bytes()
    yield "original_output_text", raw_text
    yield "original_decimal_digits_only", re.sub(rb"\D", b"", raw_text)
    for oname, ordered in orders.items():
        for f in fields:
            vals = [r[f] for r in ordered]
            for sep_name, sep in [("none", ""), ("comma", ","), ("nl", "\n"), ("space", " ")]:
                text = sep.join(str(v) for v in vals).encode()
                yield f"{oname}.{f}.decimal.{sep_name}", text
                hx = sep.join(format(v, "x") for v in vals).encode()
                yield f"{oname}.{f}.hex.{sep_name}", hx
            yield f"{oname}.{f}.varint", b"".join(varint(v) for v in vals)
            yield f"{oname}.{f}.varint_delta", b"".join(varint(abs(vals[i] - vals[i - 1]) if i else vals[i]) for i in range(len(vals)))
            # Decimal digit pairs as bytes; still just reassembling existing digits.
            digs = "".join(str(v) for v in vals)
            pair_bytes = bytes(int(digs[i:i + 2]) for i in range(0, len(digs) - 1, 2) if int(digs[i:i + 2]) < 256)
            yield f"{oname}.{f}.decimal_digit_pairs", pair_bytes
        for pair in [("c", "n"), ("n", "c"), ("p", "q"), ("cp", "cq"), ("c", "n", "p", "q")]:
            yield f"{oname}.{ '_'.join(pair) }.protobufish", b"".join(b"".join(varint((idx + 1) << 3) + varint(r[f]) for idx, f in enumerate(pair)) for r in ordered)


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*"):
        if old.is_file():
            old.unlink()
    rows = load_rows()
    positives = []
    top = []
    count = 0
    needles = [b"NHNC{", b"nhnc{", b"-----BEGIN", b"chal2", b"chal3", b"certificate", b"flag", b"PNG", b"PK\x03\x04", b"\x1f\x8b", b"\x30\x82", b"\x78\x9c", b"\x78\x01", b"\x78\xda"]
    for name, blob in candidates(rows):
        count += 1
        path = OUT / f"{name}.bin"
        path.write_bytes(blob)
        fdesc = run(["file", "-b", str(path)], timeout=5)[1] if shutil.which("file") else "file unavailable"
        hits = []
        for needle in needles:
            pos = blob.lower().find(needle.lower())
            if pos >= 0:
                hits.append((needle.hex() if any(b < 32 or b > 126 for b in needle) else needle.decode(), pos))
        flags = [m.group(0).decode("latin1", "replace") for m in re.finditer(rb"(?i)nhnc\{[^}]{0,220}\}", blob)]
        rec = None
        if hits or flags or ("data" not in fdesc and "ASCII text" not in fdesc and "Unicode text" not in fdesc):
            rec = {"name": name, "len": len(blob), "file": fdesc, "hits": hits, "flags": flags, "preview": printable(blob)}
        for kind, dec in try_decompress(blob):
            dpath = OUT / f"{name}.{kind}.dec"
            dpath.write_bytes(dec)
            if len(dec) >= 16 or pratio(dec) > 0.75 or re.search(rb"(?i)nhnc\{", dec):
                if rec is None:
                    rec = {"name": name, "len": len(blob), "file": fdesc, "hits": hits, "flags": flags, "preview": printable(blob)}
                rec.setdefault("decompress", []).append({"kind": kind, "len": len(dec), "printable": pratio(dec), "preview": printable(dec)})
        if rec:
            positives.append(rec)
        top.append((pratio(blob), len(blob), name, fdesc, printable(blob)))
    top.sort(reverse=True)
    lines = [f"rows: {len(rows)}", f"candidates: {count}", f"positive_records: {len(positives)}", "", "top printable:"]
    for item in top[:60]:
        lines.append(json.dumps({"printable": item[0], "len": item[1], "name": item[2], "file": item[3], "preview": item[4]}, ensure_ascii=False))
    lines.append("")
    lines.append("positive records:")
    for rec in positives:
        lines.append(json.dumps(rec, ensure_ascii=False))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"candidates={count} positives={len(positives)}")
    for rec in positives[:40]:
        print(json.dumps(rec, ensure_ascii=False)[:1200])


if __name__ == "__main__":
    raise SystemExit(main())
