#!/usr/bin/env python3
"""
Canonical Pratt-certificate tree hash scan.

Earlier Pratt/order scans used local factor/order features. This builds a
recursive certificate-shaped object for each 32-bit prime factor and scans
serialized/hash streams of those objects.
"""
import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")


def factor_dict_to_list(d):
    out = []
    for k, e in d.items():
        out.extend([int(k)] * int(e))
    return sorted(out)


@lru_cache(maxsize=None)
def cert_bytes(p):
    if p == 2:
        return b"P(2)"
    # Trial division is fine for recursive factors under 32-bit p-1.
    n = p - 1
    fs = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        fs.append(n)
    child = b",".join(cert_bytes(q) for q in sorted(set(fs)))
    return b"P(" + str(p).encode() + b":" + child + b")"


def scan(label, blob, hits, previews):
    for m in FLAG_RE.finditer(blob):
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0:
        hits.append((label + ":loose", blob[pos:pos + 140]))
    printable = sum(32 <= b < 127 for b in blob[:160])
    if printable >= 100:
        previews.append((printable, label, blob[:120]))


def clean(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def main():
    rows = json.loads(CACHE.read_text())
    orders = {
        "file": rows,
        "reverse": list(reversed(rows)),
        "by_p": sorted(rows, key=lambda r: r["p"]),
        "by_q": sorted(rows, key=lambda r: r["q"]),
        "by_sum": sorted(rows, key=lambda r: r["p"] + r["q"]),
        "by_diff": sorted(rows, key=lambda r: abs(r["p"] - r["q"])),
    }
    hits = []
    previews = []
    tested = 0
    for oname, ordered in orders.items():
        p_certs = [cert_bytes(r["p"]) for r in ordered]
        q_certs = [cert_bytes(r["q"]) for r in ordered]
        pair_certs = [p + b"|" + q for p, q in zip(p_certs, q_certs)]
        streams = {
            "p_sha_low": bytes(hashlib.sha256(x).digest()[0] for x in p_certs),
            "q_sha_low": bytes(hashlib.sha256(x).digest()[0] for x in q_certs),
            "pair_sha_low": bytes(hashlib.sha256(x).digest()[0] for x in pair_certs),
            "p_sha": b"".join(hashlib.sha256(x).digest() for x in p_certs),
            "q_sha": b"".join(hashlib.sha256(x).digest() for x in q_certs),
            "pair_sha": b"".join(hashlib.sha256(x).digest() for x in pair_certs),
            "p_len_low": bytes(len(x) & 0xff for x in p_certs),
            "q_len_low": bytes(len(x) & 0xff for x in q_certs),
            "pair_len_low": bytes(len(x) & 0xff for x in pair_certs),
            "p_mod95": bytes(32 + (len(x) % 95) for x in p_certs),
            "q_mod95": bytes(32 + (len(x) % 95) for x in q_certs),
            "pair_mod95": bytes(32 + (len(x) % 95) for x in pair_certs),
            "concat_prefix": b"".join(x[:32] for x in pair_certs),
        }
        for sname, blob in streams.items():
            tested += 1
            scan(f"{oname}:{sname}", blob, hits, previews)
    print("PRATTREE10_ROWS", len(rows))
    print("PRATTREE10_UNIQUE_CERTS", cert_bytes.cache_info().currsize)
    print("PRATTREE10_TESTED", tested)
    print("PRATTREE10_HITS", len(hits))
    for label, hit in hits[:80]:
        print("PRATTREE10_HIT", label, repr(hit[:160]))
    print("PRATTREE10_PREVIEWS", len(previews))
    for printable, label, blob in sorted(previews, key=lambda x: (-x[0], x[1]))[:60]:
        print("PRATTREE10_PREVIEW", printable, label, clean(blob))


if __name__ == "__main__":
    main()
