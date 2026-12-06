#!/usr/bin/env python3
from __future__ import annotations

import bz2
import gzip
import json
import lzma
import re
import zlib
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "outer_whws_section_decode_audit"
SECTIONS = CHAL / "solve" / "attempt-codex-01" / "whws_static" / "out" / "sections"

KEYWORDS = [
    b"NHNC{",
    b"flag",
    b"readflag",
    b"/readflag",
    b"/flag",
    b"/bin/sh",
    b"exec",
    b"system",
    b"shell",
    b"auth",
    b"token",
    b"process",
    b"debug",
    b"secret",
    b"ws",
    b"websocket",
    b"HTTP",
    b"GET ",
    b"POST ",
    b"ELF",
]


def section_name(path: Path) -> str:
    return re.sub(r"^\d+_", "", path.stem)


def strings(data: bytes, min_len: int = 5) -> list[str]:
    out = []
    cur = bytearray()
    for b in data:
        if b in (9, 10, 13) or 32 <= b < 127:
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append(cur.decode("utf-8", "replace"))
            cur.clear()
    if len(cur) >= min_len:
        out.append(cur.decode("utf-8", "replace"))
    return out


def score(data: bytes) -> dict:
    low = data.lower()
    hits = [kw.decode("ascii", "replace") for kw in KEYWORDS if kw.lower() in low]
    printable = sum(1 for b in data if b in (9, 10, 13) or 32 <= b < 127)
    strs = strings(data)
    bonus = sum(len(s) for s in strs if any(k.decode("ascii", "replace").lower() in s.lower() for k in KEYWORDS))
    return {
        "keyword_hits": hits,
        "printable_ratio": printable / len(data) if data else 0,
        "string_count": len(strs),
        "interesting_string_bytes": bonus,
        "score": len(hits) * 1000 + bonus + min(len(strs), 30) + int(100 * printable / len(data)) if data else 0,
        "strings": strs[:40],
    }


def xor_byte(data: bytes, key: int) -> bytes:
    return bytes(b ^ key for b in data)


def xor_repeat(a: bytes, b: bytes) -> bytes:
    if not a or not b:
        return b""
    if len(a) >= len(b):
        return bytes(x ^ b[i % len(b)] for i, x in enumerate(a))
    return bytes(a[i % len(a)] ^ x for i, x in enumerate(b))


def try_decompress(label: str, data: bytes) -> list[dict]:
    out = []
    funcs = {
        "zlib": zlib.decompress,
        "gzip": gzip.decompress,
        "bz2": bz2.decompress,
        "lzma": lzma.decompress,
    }
    for name, fn in funcs.items():
        try:
            dec = fn(data)
        except Exception:
            continue
        item = {"label": label, "codec": name, "len": len(dec), **score(dec)}
        out.append(item)
        if item["keyword_hits"] or dec.startswith(b"\x7fELF"):
            (OUT / f"{label}.{name}.bin").write_bytes(dec)
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    paths = sorted(SECTIONS.glob("*.bin"))
    sections = {section_name(p): p.read_bytes() for p in paths}
    raw = []
    for name, data in sections.items():
        sc = score(data)
        raw.append({"section": name, "len": len(data), **sc})

    single_xor_top = []
    for name, data in sections.items():
        if len(data) > 20000:
            continue
        best = []
        for key in range(1, 256):
            dec = xor_byte(data, key)
            sc = score(dec)
            if sc["keyword_hits"] or sc["printable_ratio"] > 0.82 or sc["interesting_string_bytes"]:
                best.append({"section": name, "key": key, **sc})
        best.sort(key=lambda r: r["score"], reverse=True)
        single_xor_top.extend(best[:5])

    pair_xor_top = []
    interesting_sections = {
        name: data
        for name, data in sections.items()
        if name.startswith("whcms.") or name.startswith("debug_")
    }
    names = sorted(interesting_sections)
    for i, a_name in enumerate(names):
        for b_name in names[i + 1 :]:
            a = interesting_sections[a_name]
            b = interesting_sections[b_name]
            if max(len(a), len(b)) > 9000:
                continue
            dec = xor_repeat(a, b)
            sc = score(dec)
            if sc["keyword_hits"] or sc["printable_ratio"] > 0.82 or sc["interesting_string_bytes"] > 20:
                pair_xor_top.append({"a": a_name, "b": b_name, "len": len(dec), **sc})
    pair_xor_top.sort(key=lambda r: r["score"], reverse=True)

    concat_candidates = {}
    pk_names = sorted([n for n in names if "whcms.pk." in n], key=lambda s: int(s.rsplit(".", 1)[1]))
    spread_names = sorted([n for n in names if "whcms.ai.spread." in n], key=lambda s: int(s.rsplit(".", 1)[1]))
    for label, seq in [
        ("pk_00_to_15", pk_names),
        ("pk_15_to_00", list(reversed(pk_names))),
        ("spread_00_to_23", spread_names),
        ("spread_23_to_00", list(reversed(spread_names))),
        ("vm_concat", [n for n in names if n in {"whcms.vm0", "whcms.vm1", "whcms.vm2.pad", "whcms.mem.shell"}]),
        ("debug_concat", [n for n in names if n.startswith("debug_")]),
    ]:
        if seq:
            concat_candidates[label] = b"".join(sections[n] for n in seq)

    decompressed = []
    concat_scores = []
    for label, data in concat_candidates.items():
        concat_scores.append({"label": label, "len": len(data), **score(data)})
        decompressed.extend(try_decompress(label, data))
        for key in range(1, 256):
            dec = xor_byte(data[: min(len(data), 20000)], key)
            sc = score(dec)
            if sc["keyword_hits"] or sc["printable_ratio"] > 0.86 or sc["interesting_string_bytes"] > 50:
                concat_scores.append({"label": f"{label}^0x{key:02x}", "len": len(dec), **sc})

    raw_hits = [r for r in raw if r["keyword_hits"] or r["interesting_string_bytes"]]
    report = {
        "section_dir": str(SECTIONS.relative_to(CHAL)),
        "raw": raw,
        "raw_hits": raw_hits,
        "single_xor_top": sorted(single_xor_top, key=lambda r: r["score"], reverse=True)[:200],
        "pair_xor_top": pair_xor_top[:200],
        "concat_scores": sorted(concat_scores, key=lambda r: r["score"], reverse=True)[:200],
        "decompressed": decompressed,
    }
    summary = {
        "section_count": len(sections),
        "raw_hits": [{"section": r["section"], "hits": r["keyword_hits"], "strings": r["strings"][:10]} for r in raw_hits[:80]],
        "single_xor_top": [
            {"section": r["section"], "key": r["key"], "score": r["score"], "hits": r["keyword_hits"], "strings": r["strings"][:5]}
            for r in report["single_xor_top"][:40]
        ],
        "pair_xor_top": [
            {"a": r["a"], "b": r["b"], "score": r["score"], "hits": r["keyword_hits"], "strings": r["strings"][:5]}
            for r in report["pair_xor_top"][:40]
        ],
        "concat_top": [
            {"label": r["label"], "score": r["score"], "hits": r["keyword_hits"], "strings": r["strings"][:5]}
            for r in report["concat_scores"][:40]
        ],
        "decompressed": [
            {"label": r["label"], "codec": r["codec"], "len": r["len"], "hits": r["keyword_hits"], "strings": r["strings"][:5]}
            for r in decompressed[:40]
        ],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
