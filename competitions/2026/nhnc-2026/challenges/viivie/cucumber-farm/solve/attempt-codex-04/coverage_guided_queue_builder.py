#!/usr/bin/env python3
"""Build a compact queue that maximizes modeled parser-differential coverage."""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "coverage-guided-queue-payloads"


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no files match {pattern}")
    return paths[-1]


def load_records() -> dict[str, dict]:
    recs = {}
    for pattern in [
        "priority-live-queue-payloads/*/manifest.json",
        "selected-rce-variant-payloads/*/manifest.json",
        "inner-unicode-boundary-payloads/*/manifest.json",
        "outer-hex-differential-payloads/*/manifest.json",
        "text-outer-normalization-payloads/*/manifest.json",
        "digest-truncation-payloads/*/manifest.json",
    ]:
        try:
            path = latest(pattern)
        except SystemExit:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for rec in data.get("selected", []):
            rec = dict(rec)
            rec.setdefault("source_manifest", str(path.relative_to(HERE)))
            recs[rec["selected_file"]] = rec
    return recs


def model_pairs(hit: dict) -> set[str]:
    pairs = set()
    for verifier in hit.get("verifier_models", []):
        for loader in hit.get("loader_models", []):
            pairs.add(f"{verifier}->{loader}")
    return pairs


def main() -> int:
    coverage_path = latest("parser-model-coverage-output/*/summary.json")
    coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
    recs = load_records()

    candidates = []
    for hit in coverage.get("hits", []):
        rec = recs.get(hit["selected_file"])
        if not rec:
            continue
        pairs = model_pairs(hit)
        payload_path = HERE / rec["selected_file"]
        if not payload_path.exists():
            continue
        rec = dict(rec)
        rec["coverage_model_pairs"] = sorted(pairs)
        rec["coverage_pair_count"] = len(pairs)
        rec["coverage_source"] = str(coverage_path.relative_to(HERE))
        rec["body_sha256"] = rec.get("body_sha256") or hashlib.sha256(payload_path.read_bytes()).hexdigest()
        candidates.append(rec)

    selected = []
    covered: set[str] = set()
    seen_hashes = set()
    while candidates and len(selected) < 64:
        def key(rec: dict):
            pairs = set(rec["coverage_model_pairs"])
            new = len(pairs - covered)
            reliability = 0
            text = " ".join(str(rec.get(k, "")) for k in ("label", "loader_target", "rce_variant"))
            if "multi_write" in text:
                reliability += 25
            if "noeval_" in text:
                reliability += 40
            if "manual_noeval" in text:
                reliability += 65
            if "subprocess_getoutput" in text or "subprocess_check_output" in text:
                reliability += 30
            if "os_system" in text:
                reliability += 24
            if "raise_output" in text:
                reliability += 30
            if "raise_multi_write" in text:
                reliability += 45
            if "p0_" in text:
                reliability += 8
            if "flagonly_" in text:
                reliability += 18
            if "direct_" in text:
                reliability += 10
            if "write_webroot" in text:
                reliability += 20
            if "top_level_eval_dict" in text:
                reliability += 10
            return (new, len(pairs), reliability, -int(rec.get("body_len", 999999)))

        candidates.sort(key=key, reverse=True)
        rec = candidates.pop(0)
        if rec["body_sha256"] in seen_hashes:
            continue
        pairs = set(rec["coverage_model_pairs"])
        if not (pairs - covered) and len(selected) >= 24:
            break
        seen_hashes.add(rec["body_sha256"])
        rec["coverage_new_pairs_at_select"] = sorted(pairs - covered)
        selected.append(rec)
        covered.update(pairs)

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "coverage_source": str(coverage_path.relative_to(HERE)),
        "selected_count": len(selected),
        "covered_pair_count": len(covered),
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# coverage_guided_queue",
        "",
        f"coverage_source: `{coverage_path.relative_to(HERE)}`",
        f"selected_count: {len(selected)}",
        f"covered_pair_count: {len(covered)}",
        "",
    ]
    for rec in selected:
        lines.append(
            f"- pairs={rec['coverage_pair_count']} new={len(rec['coverage_new_pairs_at_select'])} "
            f"target=`{rec.get('loader_target')}` file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
