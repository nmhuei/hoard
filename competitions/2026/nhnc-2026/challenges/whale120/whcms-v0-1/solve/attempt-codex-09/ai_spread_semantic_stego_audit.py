#!/usr/bin/env python3
from __future__ import annotations

import itertools
import json
import re
import zlib
import gzip
import bz2
import lzma
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "ai_spread_semantic_stego_audit"
SECTIONS = CHAL / "solve" / "attempt-codex-01" / "whws_static" / "out" / "sections"

KEYWORDS = [b"NHNC{", b"flag", b"readflag", b"/flag", b"whcms", b"token", b"secret", b"admin", b"shell", b"exec"]


def sec_name(path: Path) -> str:
    return re.sub(r"^\d+_", "", path.stem)


def ascii_runs(data: bytes, min_len: int = 5) -> list[dict]:
    runs = []
    start = None
    cur = bytearray()
    for i, b in enumerate(data):
        if b in (9, 10, 13) or 32 <= b < 127:
            if start is None:
                start = i
            cur.append(b)
        else:
            if start is not None and len(cur) >= min_len:
                runs.append({"start": start, "end": i, "text": cur.decode("utf-8", "replace")})
            start = None
            cur.clear()
    if start is not None and len(cur) >= min_len:
        runs.append({"start": start, "end": len(data), "text": cur.decode("utf-8", "replace")})
    return runs


def residue(data: bytes, runs: list[dict]) -> bytes:
    keep = bytearray()
    covered = [False] * len(data)
    for r in runs:
        for i in range(r["start"], r["end"]):
            covered[i] = True
    for i, b in enumerate(data):
        if not covered[i] and b not in (0, 10, 13):
            keep.append(b)
    return bytes(keep)


def printable(data: bytes) -> str:
    return "".join(chr(b) if b in (9, 10, 13) or 32 <= b < 127 else "." for b in data)


def score_bytes(data: bytes) -> dict:
    low = data.lower()
    hits = [k.decode() for k in KEYWORDS if k.lower() in low]
    ratio = sum(1 for b in data if b in (9, 10, 13) or 32 <= b < 127) / len(data) if data else 0
    return {"len": len(data), "hits": hits, "printable_ratio": ratio, "preview": printable(data[:300])}


def seq_to_bytes(values: list[int], mode: str) -> bytes:
    if mode == "raw8":
        return bytes(v & 0xFF for v in values)
    if mode == "diff8":
        return bytes((b - a) & 0xFF for a, b in zip(values, values[1:]))
    if mode == "xor8":
        return bytes((a ^ b) & 0xFF for a, b in zip(values, values[1:]))
    if mode == "low4_pack":
        vals = [v & 0xF for v in values]
        return bytes((vals[i] << 4) | vals[i + 1] for i in range(0, len(vals) - 1, 2))
    if mode == "high4_pack":
        vals = [(v >> 4) & 0xF for v in values]
        return bytes((vals[i] << 4) | vals[i + 1] for i in range(0, len(vals) - 1, 2))
    raise ValueError(mode)


def try_decompress(label: str, data: bytes) -> list[dict]:
    out = []
    for name, fn in {"zlib": zlib.decompress, "gzip": gzip.decompress, "bz2": bz2.decompress, "lzma": lzma.decompress}.items():
        try:
            dec = fn(data)
        except Exception:
            continue
        out.append({"label": label, "codec": name, **score_bytes(dec)})
        if any(k in dec.lower() for k in KEYWORDS):
            (OUT / f"{label}.{name}.bin").write_bytes(dec)
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    spread = {}
    for path in SECTIONS.glob("*whcms.ai.spread.*.bin"):
        m = re.search(r"spread\.(\d+)", path.name)
        if not m:
            continue
        spread[int(m.group(1))] = path.read_bytes()
    records = []
    for slot, data in sorted(spread.items()):
        runs = ascii_runs(data)
        rec = {
            "slot": slot,
            "size": len(data),
            "runs": runs,
            "run_count": len(runs),
            "starts": [r["start"] for r in runs],
            "lengths": [r["end"] - r["start"] for r in runs],
            "residue_len": len(residue(data, runs)),
            "residue_score": score_bytes(residue(data, runs)),
            "texts": [r["text"] for r in runs[:80]],
        }
        records.append(rec)

    candidates = []
    orders = {
        "slot_asc": sorted(records, key=lambda r: r["slot"]),
        "slot_desc": sorted(records, key=lambda r: r["slot"], reverse=True),
    }
    fields = {
        "size": lambda r: [r["size"]],
        "run_count": lambda r: [r["run_count"]],
        "residue_len": lambda r: [r["residue_len"]],
        "starts": lambda r: r["starts"],
        "lengths": lambda r: r["lengths"],
        "first_start_each_rep": lambda r: r["starts"][1:6] if len(r["starts"]) >= 6 else r["starts"],
    }
    modes = ["raw8", "diff8", "xor8", "low4_pack", "high4_pack"]
    for order_name, rows in orders.items():
        for field_name, getter in fields.items():
            values = list(itertools.chain.from_iterable(getter(r) for r in rows))
            if len(values) < 2:
                continue
            for mode in modes:
                data = seq_to_bytes(values, mode)
                sc = score_bytes(data)
                if sc["hits"] or sc["printable_ratio"] > 0.55:
                    candidates.append({"label": f"{order_name}:{field_name}:{mode}", "values_len": len(values), **sc})
                candidates.extend(try_decompress(f"{order_name}_{field_name}_{mode}", data))

    # Residues concatenated by slot are a second channel distinct from raw strings.
    for order_name, rows in orders.items():
        data = b"".join(residue(spread[r["slot"]], ascii_runs(spread[r["slot"]])) for r in rows)
        sc = score_bytes(data)
        candidates.append({"label": f"{order_name}:residue_concat", **sc})
        candidates.extend(try_decompress(f"{order_name}_residue_concat", data))
        for key in range(1, 256):
            dec = bytes(b ^ key for b in data)
            sc = score_bytes(dec)
            if sc["hits"] or sc["printable_ratio"] > 0.65:
                candidates.append({"label": f"{order_name}:residue_concat^0x{key:02x}", **sc})

    candidates.sort(key=lambda r: (len(r.get("hits", [])), r.get("printable_ratio", 0), r.get("len", 0)), reverse=True)
    report = {"records": records, "candidates": candidates}
    summary = {
        "slot_count": len(records),
        "size_sequence": [r["size"] for r in sorted(records, key=lambda x: x["slot"])],
        "run_count_sequence": [r["run_count"] for r in sorted(records, key=lambda x: x["slot"])],
        "residue_len_sequence": [r["residue_len"] for r in sorted(records, key=lambda x: x["slot"])],
        "top_candidates": candidates[:80],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
