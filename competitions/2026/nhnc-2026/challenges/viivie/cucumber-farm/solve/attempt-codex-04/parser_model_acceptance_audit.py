#!/usr/bin/env python3
"""Static acceptance audit for generated payloads under vulnerable parser models.

This does not execute pickle payloads. It asks: for each modeled logic bug, does
the verifier see README sample 5 while the loader sees nonce-bearing attacker
pickle bytes?
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import importlib.util
import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORACLE = HERE / "live_logic_bypass_oracle.py"
OUT_ROOT = HERE / "parser-model-acceptance-output"
HEX_RUN_RE = re.compile(rb"[0-9a-fA-F]{80,}")
B64_RUN_RE = re.compile(rb"[A-Za-z0-9+/=]{80,}")
SEPARATORS = [b"\xef\xbb\xbf", b"\xc2\xa0", b"\xe2\x80\x8b", b"\xe2\x81\xa0", b"\xef\xbf\xbd", b"\x00"]


def load_oracle():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE)
    mod = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


ORACLE_MOD = load_oracle()
SAMPLE5 = ORACLE_MOD.SAMPLES[5]
SAMPLE5_INNER = (SAMPLE5["b64"] + SAMPLE5["digest"]).encode("ascii")
SAMPLE5_RAW = base64.b64decode(SAMPLE5["b64"], validate=True)
SAMPLE5_RAW_SHA = hashlib.sha256(SAMPLE5_RAW).hexdigest()


def latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def load_rows() -> list[dict]:
    patterns = [
        "live-superqueue-payloads/*/manifest.json",
        "hit-escalation-payloads/*/manifest.json",
        "coverage-guided-queue-payloads/*/manifest.json",
        "priority-live-queue-payloads/*/manifest.json",
        "selected-rce-variant-payloads/*/manifest.json",
        "inner-unicode-boundary-payloads/*/manifest.json",
        "outer-hex-differential-payloads/*/manifest.json",
        "text-outer-normalization-payloads/*/manifest.json",
        "digest-truncation-payloads/*/manifest.json",
    ]
    rows: list[dict] = []
    seen = set()
    for pattern in patterns:
        path = latest(pattern)
        if not path:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for rec in data.get("selected", []):
            rec = dict(rec)
            selected_file = rec.get("selected_file")
            if not selected_file or selected_file in seen:
                continue
            seen.add(selected_file)
            rec["source_manifest"] = str(path.relative_to(HERE))
            rows.append(rec)
    return rows


def body_for(rec: dict) -> bytes | None:
    path = HERE / str(rec.get("selected_file", ""))
    if not path.exists():
        return None
    return path.read_bytes()


def hex_runs(body: bytes) -> list[bytes]:
    runs = [m.group(0) for m in HEX_RUN_RE.finditer(body)]
    return runs or [body.strip()]


def unhex(run: bytes) -> bytes | None:
    try:
        if len(run) % 2:
            return None
        return binascii.unhexlify(run)
    except Exception:
        return None


def split_inner(inner: bytes) -> tuple[bytes, bytes] | None:
    if len(inner) < 64:
        return None
    return inner[:-64], inner[-64:]


def b64decode_loose(data: bytes) -> bytes | None:
    try:
        return base64.b64decode(data, validate=False)
    except Exception:
        return None


def is_sample_inner(inner: bytes) -> bool:
    return inner == SAMPLE5_INNER


def is_sample_decoded(b64ish: bytes) -> bool:
    raw = b64decode_loose(b64ish)
    return raw is not None and hashlib.sha256(raw).hexdigest() == SAMPLE5_RAW_SHA


def attacker_raw(raw: bytes | None) -> bool:
    if not raw:
        return False
    return b"CDX04_VERIFY" in raw or b"CDX04_RCE" in raw or b"flagonly" in raw or b"NHNC{" in raw


def model_outer_first_last(body: bytes) -> bytes | None:
    runs = hex_runs(body)
    if len(runs) < 2:
        return None
    first = unhex(runs[0])
    last = unhex(runs[-1])
    if first is None or last is None or not is_sample_inner(first):
        return None
    parts = split_inner(last)
    return b64decode_loose(parts[0]) if parts else None


def model_outer_last_first(body: bytes) -> bytes | None:
    runs = hex_runs(body)
    if len(runs) < 2:
        return None
    first = unhex(runs[0])
    last = unhex(runs[-1])
    if first is None or last is None or not is_sample_inner(last):
        return None
    parts = split_inner(first)
    return b64decode_loose(parts[0]) if parts else None


def model_b64_first_last_segment(body: bytes) -> bytes | None:
    inner = unhex(body.strip())
    if inner is None:
        return None
    parts = split_inner(inner)
    if not parts:
        return None
    b64ish, digest = parts
    if digest != SAMPLE5["digest"].encode("ascii"):
        return None
    runs = [m.group(0) for m in B64_RUN_RE.finditer(b64ish)]
    if len(runs) < 2 or not is_sample_decoded(runs[0]):
        return None
    return b64decode_loose(runs[-1])


def model_inner_separator_first_last(body: bytes) -> bytes | None:
    inner = unhex(body.strip())
    if inner is None:
        return None
    for sep in SEPARATORS:
        chunks = [chunk for chunk in inner.split(sep) if chunk]
        if len(chunks) < 2:
            continue
        if not is_sample_inner(chunks[0]):
            continue
        parts = split_inner(chunks[-1])
        if parts:
            return b64decode_loose(parts[0])
    return None


def model_digest_len_skip(body: bytes) -> bytes | None:
    inner = unhex(body.strip())
    if inner is None:
        return None
    parts = split_inner(inner)
    if parts:
        b64ish, digest = parts
        if len(digest) == 64:
            return None
        return b64decode_loose(b64ish)
    return b64decode_loose(inner)


MODELS = {
    "outer_first_verifies_last_loads": model_outer_first_last,
    "outer_last_verifies_first_loads": model_outer_last_first,
    "b64_first_segment_verifies_last_loads": model_b64_first_last_segment,
    "inner_separator_first_verifies_last_loads": model_inner_separator_first_last,
    "digest_len_non64_skip_loads": model_digest_len_skip,
}


def model_digest_metadata_non64_skip(rec: dict, body: bytes) -> bytes | None:
    if "digest-truncation-payloads" not in str(rec.get("source_manifest", "")):
        return None
    digest_len = rec.get("digest_len")
    if not isinstance(digest_len, int) or digest_len == 64:
        return None
    inner = unhex(body.strip())
    if inner is None:
        return None
    if digest_len == 0:
        b64ish = inner
    elif len(inner) > digest_len:
        b64ish = inner[:-digest_len]
    else:
        return None
    return b64decode_loose(b64ish)


REC_MODELS = {
    "digest_metadata_non64_skip_loads": model_digest_metadata_non64_skip,
}


def main() -> int:
    rows = load_rows()
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    hits = []
    counts = {name: 0 for name in MODELS}
    counts.update({name: 0 for name in REC_MODELS})
    for rec in rows:
        body = body_for(rec)
        if body is None:
            continue
        for name, fn in MODELS.items():
            raw = fn(body)
            if attacker_raw(raw):
                counts[name] += 1
                hits.append(
                    {
                        "model": name,
                        "label": rec.get("label"),
                        "selected_file": rec.get("selected_file"),
                        "rce_variant": rec.get("rce_variant"),
                        "loader_target": rec.get("loader_target"),
                        "body_len": rec.get("body_len", len(body)),
                        "source_manifest": rec.get("source_manifest"),
                        "raw_len": len(raw) if raw else 0,
                        "raw_sha256": hashlib.sha256(raw).hexdigest() if raw else "",
                    }
                )
        for name, fn in REC_MODELS.items():
            raw = fn(rec, body)
            if attacker_raw(raw):
                counts[name] += 1
                hits.append(
                    {
                        "model": name,
                        "label": rec.get("label"),
                        "selected_file": rec.get("selected_file"),
                        "rce_variant": rec.get("rce_variant"),
                        "loader_target": rec.get("loader_target"),
                        "body_len": rec.get("body_len", len(body)),
                        "source_manifest": rec.get("source_manifest"),
                        "raw_len": len(raw) if raw else 0,
                        "raw_sha256": hashlib.sha256(raw).hexdigest() if raw else "",
                    }
                )
    summary = {
        "row_count": len(rows),
        "model_counts": counts,
        "hit_count": len(hits),
        "top_hits": hits[:80],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    lines = ["# parser_model_acceptance_audit", "", f"row_count: {len(rows)}", f"hit_count: {len(hits)}", "", "model_counts:"]
    lines.extend(f"- `{k}`: {v}" for k, v in counts.items())
    lines.append("")
    for hit in hits[:80]:
        lines.append(f"- model=`{hit['model']}` variant=`{hit.get('rce_variant')}` file=`{hit['selected_file']}`")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if hits else 1


if __name__ == "__main__":
    raise SystemExit(main())
