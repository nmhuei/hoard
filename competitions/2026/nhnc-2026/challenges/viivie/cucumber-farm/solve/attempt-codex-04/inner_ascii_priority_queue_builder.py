#!/usr/bin/env python3
"""Select a compact live queue from inner ASCII delimiter payloads."""
from __future__ import annotations

import hashlib
import json
import shutil
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "inner-ascii-priority-payloads"


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no path matches {pattern}")
    return paths[-1]


def score(rec: dict[str, Any]) -> int:
    variant = str(rec.get("rce_variant", ""))
    pattern = str(rec.get("pattern", ""))
    sep = str(rec.get("separator", ""))
    value = 0
    if "subprocess_getoutput" in variant:
        value += 180
    if "subprocess_check_output" in variant:
        value += 130
    if "flagonly" in variant:
        value += 120
    if "noeval" in variant:
        value += 90
    if "manual_noeval" in variant:
        value += 80
    if variant.startswith("p0_"):
        value += 70
    if "_state" in variant:
        value += 35
    if "raise_output" in variant:
        value += 45
    if "multi_write" in variant:
        value += 15
    if pattern in {"valid_inner_sep_rce_inner", "valid_b64_sep_rce_b64_sep_digest"}:
        value += 70
    if pattern in {"payload_sig_payload_sig", "save_digest_save_digest", "jsonish_valid_then_rce"}:
        value += 55
    if pattern.startswith("rce_"):
        value += 25
    if sep in {"lf", "crlf", "pipe", "colon", "amp", "semicolon", "space"}:
        value += 30
    if sep in {"dot", "question", "hash"}:
        value += 15
    value -= int(rec.get("body_len", 0)) // 400
    return value


def feature_keys(rec: dict[str, Any]) -> list[str]:
    variant = str(rec.get("rce_variant", ""))
    return [
        f"pattern:{rec.get('pattern')}",
        f"separator:{rec.get('separator')}",
        "style:subprocess_getoutput" if "subprocess_getoutput" in variant else "",
        "style:state" if "_state" in variant else "",
        "style:manual" if "manual_noeval" in variant else "",
        "style:p0" if variant.startswith("p0_") else "",
        "style:flagonly" if "flagonly" in variant else "",
    ]


def body_hash(rec: dict[str, Any]) -> str:
    body = (HERE / rec["selected_file"]).read_bytes()
    return hashlib.sha256(body).hexdigest()


def main() -> int:
    manifest_path = latest("inner-ascii-delimiter-payloads/*/manifest.json")
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows = [dict(rec) for rec in data.get("selected", [])]
    rows.sort(key=lambda rec: (-score(rec), rec.get("body_len", 0), rec.get("selected_file", "")))

    selected: list[dict[str, Any]] = []
    selected_files = set()
    covered = set()
    required = set()
    for rec in rows:
        required.update(key for key in feature_keys(rec) if key)

    # First pass: greedily cover pattern/separator/style features.
    while len(selected) < 96:
        best = None
        best_key = None
        for rec in rows:
            path = rec.get("selected_file")
            if path in selected_files:
                continue
            gain = len({key for key in feature_keys(rec) if key and key not in covered})
            if gain <= 0 and len(selected) >= 48:
                continue
            key = (gain, score(rec), -int(rec.get("body_len", 0)))
            if best is None or key > best_key:
                best = rec
                best_key = key
        if best is None:
            break
        selected.append(best)
        selected_files.add(best["selected_file"])
        covered.update(key for key in feature_keys(best) if key)
        if covered >= required and len(selected) >= 48:
            break

    # Fill by score.
    for rec in rows:
        if len(selected) >= 96:
            break
        if rec.get("selected_file") in selected_files:
            continue
        selected.append(rec)
        selected_files.add(rec["selected_file"])

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    payload_dir = out_dir / "payloads"
    payload_dir.mkdir(parents=True, exist_ok=True)
    for idx, rec in enumerate(selected, 1):
        src = HERE / rec["selected_file"]
        dst = payload_dir / Path(rec["selected_file"]).name
        shutil.copy2(src, dst)
        rec["inner_ascii_priority_rank"] = idx
        rec["inner_ascii_priority_score"] = score(rec)
        rec["body_sha256"] = body_hash(rec)
        rec["source_manifest"] = str(manifest_path.relative_to(HERE))
        rec["priority_file"] = str(dst.relative_to(HERE))

    counts: dict[str, dict[str, int]] = {"patterns": {}, "separators": {}, "variants": {}}
    for rec in selected:
        for bucket, key in (
            ("patterns", str(rec.get("pattern"))),
            ("separators", str(rec.get("separator"))),
            ("variants", str(rec.get("rce_variant"))),
        ):
            counts[bucket][key] = counts[bucket].get(key, 0) + 1

    out = {
        "source_manifest": str(manifest_path.relative_to(HERE)),
        "candidate_count": len(rows),
        "selected_count": len(selected),
        "coverage_feature_count": len(covered),
        "required_feature_count": len(required),
        "counts": counts,
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
