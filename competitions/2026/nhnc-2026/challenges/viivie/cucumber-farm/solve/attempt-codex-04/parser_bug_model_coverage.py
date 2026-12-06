#!/usr/bin/env python3
"""Audit generated payload coverage against plausible parser-differential models."""
from __future__ import annotations

import base64
import binascii
import hashlib
import importlib.util
import json
import re
import sys
import time
import unicodedata
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORACLE = HERE / "live_logic_bypass_oracle.py"
OUT = HERE / "parser-model-coverage-output"
HEX_RUN = re.compile(r"[0-9A-Fa-f]{96,}")


def load_oracle():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no files match {pattern}")
    return paths[-1]


def fromhex_text(text: str) -> bytes | None:
    try:
        return bytes.fromhex(text)
    except Exception:
        return None


def hex_runs(text: str) -> list[str]:
    return HEX_RUN.findall(text)


def outer_candidates(body: bytes) -> dict[str, list[bytes]]:
    text_latin = body.decode("latin1", "ignore")
    text_utf8 = body.decode("utf-8", "ignore")
    models: dict[str, list[bytes]] = {}

    def add(name: str, value: bytes | None) -> None:
        if value is not None:
            models.setdefault(name, []).append(value)

    add("strict_ascii_fromhex_all", fromhex_text(body.decode("ascii", "ignore")))
    lines = body.splitlines()
    if lines:
        add("first_raw_line_fromhex", fromhex_text(lines[0].decode("ascii", "ignore")))
        add("last_raw_line_fromhex", fromhex_text(lines[-1].decode("ascii", "ignore")))
    runs = hex_runs(text_latin)
    if runs:
        add("first_hex_run", fromhex_text(runs[0]))
        add("last_hex_run", fromhex_text(runs[-1]))
    unquoted = urllib.parse.unquote_to_bytes(body.decode("latin1", "ignore")).decode("latin1", "ignore")
    unruns = hex_runs(unquoted)
    if unruns:
        add("percent_first_hex_run", fromhex_text(unruns[0]))
        add("percent_last_hex_run", fromhex_text(unruns[-1]))
    parsed = urllib.parse.parse_qs(body.decode("latin1", "ignore"), keep_blank_values=True)
    for key in ("save", "alt"):
        if key in parsed and parsed[key]:
            add(f"form_{key}_fromhex", fromhex_text(parsed[key][0]))
    sig_text = body.decode("utf-8-sig", "ignore")
    sig_runs = hex_runs(sig_text)
    if sig_runs:
        add("utf8sig_first_hex_run", fromhex_text(sig_runs[0]))
        add("utf8sig_last_hex_run", fromhex_text(sig_runs[-1]))
    for encoding in ("utf-16", "utf-16le", "utf-16be"):
        try:
            decoded = body.decode(encoding, "ignore")
        except Exception:
            continue
        druns = hex_runs(decoded)
        if druns:
            add(f"{encoding}_first_hex_run", fromhex_text(druns[0]))
            add(f"{encoding}_last_hex_run", fromhex_text(druns[-1]))
    cleaned = text_utf8.replace("\u200b", "").replace("\u00a0", "")
    cruns = hex_runs(cleaned)
    if cruns:
        add("unicode_clean_first_hex_run", fromhex_text(cruns[0]))
        add("unicode_clean_last_hex_run", fromhex_text(cruns[-1]))
    normalized = unicodedata.normalize("NFKC", text_utf8)
    nruns = hex_runs(normalized)
    if nruns:
        add("nfkc_first_hex_run", fromhex_text(nruns[0]))
        add("nfkc_last_hex_run", fromhex_text(nruns[-1]))
    no_0x = re.sub(r"\b0x", "", text_latin, flags=re.I)
    oxruns = hex_runs(no_0x)
    if oxruns:
        add("strip_0x_first_hex_run", fromhex_text(oxruns[0]))
        add("strip_0x_last_hex_run", fromhex_text(oxruns[-1]))

    deduped = {}
    for name, values in models.items():
        seen = set()
        out = []
        for value in values:
            digest = hashlib.sha256(value).hexdigest()
            if digest not in seen:
                seen.add(digest)
                out.append(value)
        deduped[name] = out
    return deduped


def inner_info(inner: bytes) -> dict:
    info = {"inner_len": len(inner), "inner_sha256": hashlib.sha256(inner).hexdigest()}
    if len(inner) < 64:
        info["error"] = "short-inner"
        return info
    b64ish = inner[:-64]
    digest = inner[-64:]
    info["digest_text"] = digest.decode("ascii", "replace")
    try:
        decoded = base64.b64decode(b64ish)
        info["pickle_len"] = len(decoded)
        info["pickle_sha256"] = hashlib.sha256(decoded).hexdigest()
        preview = decoded[:4000]
        info["has_rce_marker"] = b"CDX04_VERIFY" in preview or b"CDX04_RCE" in preview or b"codex04_rce_probe" in preview
    except Exception as exc:
        info["error"] = type(exc).__name__ + ":" + str(exc)
        info["has_rce_marker"] = False
    return info


def main() -> int:
    oracle = load_oracle()
    sample = oracle.SAMPLES[5]
    original_pickle = base64.b64decode(sample["b64"])
    original_sha = hashlib.sha256(original_pickle).hexdigest()
    valid_inner_sha = hashlib.sha256((sample["b64"] + sample["digest"]).encode("ascii")).hexdigest()

    manifests = [
        latest("priority-live-queue-payloads/*/manifest.json"),
        latest("selected-rce-variant-payloads/*/manifest.json"),
        latest("outer-hex-differential-payloads/*/manifest.json"),
        latest("text-outer-normalization-payloads/*/manifest.json"),
        latest("digest-truncation-payloads/*/manifest.json"),
    ]
    records = []
    for manifest_path in manifests:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        for rec in data.get("selected", []):
            if "rce" not in str(rec.get("loader_target", "")).lower() and "rce" not in str(rec.get("rce_variant", "")).lower():
                continue
            rec = dict(rec)
            rec["source_manifest"] = str(manifest_path.relative_to(HERE))
            records.append(rec)

    hits = []
    model_counts: dict[str, int] = {}
    for rec in records:
        payload_path = HERE / rec["selected_file"]
        if not payload_path.exists():
            continue
        body = payload_path.read_bytes()
        candidates = outer_candidates(body)
        infos = []
        for model, inners in candidates.items():
            for inner in inners:
                info = inner_info(inner)
                info["model"] = model
                info["valid_sample_inner"] = info["inner_sha256"] == valid_inner_sha
                info["valid_sample_pickle"] = info.get("pickle_sha256") == original_sha and info.get("digest_text") == sample["digest"]
                infos.append(info)
        verifier_models = [i["model"] for i in infos if i.get("valid_sample_pickle")]
        loader_models = [i["model"] for i in infos if i.get("has_rce_marker")]
        if verifier_models and loader_models:
            hit = {
                "label": rec.get("label"),
                "selected_file": rec["selected_file"],
                "source_manifest": rec["source_manifest"],
                "verifier_models": sorted(set(verifier_models)),
                "loader_models": sorted(set(loader_models)),
            }
            hits.append(hit)
            for vm in hit["verifier_models"]:
                for lm in hit["loader_models"]:
                    model_counts[f"{vm} -> {lm}"] = model_counts.get(f"{vm} -> {lm}", 0) + 1

    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "manifests": [str(p.relative_to(HERE)) for p in manifests],
        "record_count": len(records),
        "hit_count": len(hits),
        "model_counts": dict(sorted(model_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "hits": hits[:300],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# parser_bug_model_coverage",
        "",
        f"record_count: {len(records)}",
        f"hit_count: {len(hits)}",
        "",
        "model_counts:",
    ]
    for key, count in summary["model_counts"].items():
        lines.append(f"- `{key}`: {count}")
    lines.append("")
    for hit in hits[:80]:
        lines.append(
            f"- file=`{hit['selected_file']}` verifier={hit['verifier_models']} loader={hit['loader_models']}"
        )
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if hits else 1


if __name__ == "__main__":
    raise SystemExit(main())
