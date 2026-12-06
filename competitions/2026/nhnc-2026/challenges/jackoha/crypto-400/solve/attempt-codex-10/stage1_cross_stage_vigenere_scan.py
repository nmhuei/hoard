#!/usr/bin/env python3
"""
Cross-stage additive/Vigenere key transforms.

Prior cross-stage scan tested repeating XOR keys from the known Stage 2/3 flags.
This tests modular addition/subtraction and printable-95 Vigenere transforms over
structured Stage 1 byte streams.
"""
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"
OUTTXT = ROOT / "solve" / "attempt-codex-04" / "stage1_output.txt"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")

STAGE2 = b"NHNC{53c0nd_f14g_bu7_6767676767676767_41m057_501v3_7h3_ch41_k33p_g01ng_6767676767676767676767}"
STAGE3 = b"NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}"


def fixed(x, n=8, endian="big"):
    return (x & ((1 << (8 * n)) - 1)).to_bytes(n, endian)


def minb(x):
    return b"\x00" if x == 0 else x.to_bytes((x.bit_length() + 7) // 8, "big")


def repkey(data, key, mode):
    out = bytearray()
    if not key:
        return b""
    for i, b in enumerate(data):
        k = key[i % len(key)]
        if mode == "add":
            out.append((b + k) & 0xff)
        elif mode == "sub":
            out.append((b - k) & 0xff)
        elif mode == "rsub":
            out.append((k - b) & 0xff)
        elif mode == "add95":
            out.append(32 + (((b - 32) + (k - 32)) % 95) if 32 <= b < 127 and 32 <= k < 127 else b)
        elif mode == "sub95":
            out.append(32 + (((b - 32) - (k - 32)) % 95) if 32 <= b < 127 and 32 <= k < 127 else b)
        else:
            raise ValueError(mode)
    return bytes(out)


def scan(label, blob, hits, previews):
    for m in FLAG_RE.finditer(blob):
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0:
        hits.append((label + ":loose", blob[pos:pos + 140]))
    printable = sum(32 <= b < 127 for b in blob[:180])
    if printable >= 120:
        previews.append((printable, label, blob[:120]))


def clean(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def main():
    rows = json.loads(CACHE.read_text())
    orders = {
        "file": rows,
        "reverse": list(reversed(rows)),
        "by_c": sorted(rows, key=lambda r: r["c"]),
        "by_n": sorted(rows, key=lambda r: r["n"]),
        "by_p": sorted(rows, key=lambda r: r["p"]),
        "by_q": sorted(rows, key=lambda r: r["q"]),
    }
    keys = {
        "stage2": STAGE2,
        "stage2_body": STAGE2[5:-1],
        "stage3": STAGE3,
        "stage3_body": STAGE3[5:-1],
        "stage23": STAGE2 + STAGE3,
        "stage32": STAGE3 + STAGE2,
        "onsec": b"Unofficial ONsec crypto certificate",
        "ports": b"8000:13412:1337:6767",
    }
    streams = {"raw_output_text": OUTTXT.read_bytes()}
    for oname, ordered in orders.items():
        fields = {
            "c": [r["c"] for r in ordered],
            "n": [r["n"] for r in ordered],
            "p": [r["p"] for r in ordered],
            "q": [r["q"] for r in ordered],
            "cp": [r["c"] % r["p"] for r in ordered],
            "cq": [r["c"] % r["q"] for r in ordered],
            "lp": [r["lp_c"] for r in ordered],
            "lq": [r["lq_c"] for r in ordered],
        }
        for fname, vals in fields.items():
            streams[f"{oname}_{fname}_low"] = bytes(v & 0xff for v in vals)
            streams[f"{oname}_{fname}_fixed8be"] = b"".join(fixed(v, 8, "big") for v in vals)
            streams[f"{oname}_{fname}_fixed8le"] = b"".join(fixed(v, 8, "little") for v in vals)
            streams[f"{oname}_{fname}_min"] = b"".join(minb(v) for v in vals)
        streams[f"{oname}_pairs_fixed8be"] = b"".join(fixed(r["c"], 8, "big") + fixed(r["n"], 8, "big") for r in ordered)
        streams[f"{oname}_factors_fixed4be"] = b"".join(fixed(r["p"], 4, "big") + fixed(r["q"], 4, "big") for r in ordered)

    hits = []
    previews = []
    tested = 0
    for sname, data in streams.items():
        zero_frac = data.count(0) / max(1, len(data))
        for kname, key in keys.items():
            for mode in ["add", "sub", "rsub", "add95", "sub95"]:
                if zero_frac > 0.20 and mode in {"add", "rsub"}:
                    continue
                tested += 1
                blob = repkey(data, key, mode)
                scan(f"{sname}:{kname}:{mode}", blob, hits, previews)
    print("VIG10_STREAMS", len(streams))
    print("VIG10_TESTED", tested)
    print("VIG10_HITS", len(hits))
    for label, hit in hits[:80]:
        print("VIG10_HIT", label, repr(hit[:180]))
    print("VIG10_PREVIEWS", len(previews))
    for printable, label, blob in sorted(previews, key=lambda x: (-x[0], x[1]))[:60]:
        print("VIG10_PREVIEW", printable, label, clean(blob))


if __name__ == "__main__":
    main()
