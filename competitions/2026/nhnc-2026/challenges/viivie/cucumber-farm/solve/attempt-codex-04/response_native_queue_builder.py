#!/usr/bin/env python3
"""Build a replay manifest whose marker appears in load-response JSON/error text."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "response-native-payloads"


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no path matches {pattern}")
    return paths[-1]


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def best_native_hit(row: dict[str, Any], max_truncation: int) -> dict[str, Any] | None:
    hits = []
    for hit in row.get("surface_hits") or []:
        surface = str(hit.get("surface", ""))
        limit = hit.get("min_full_marker_truncation")
        if surface.startswith("probe_file:"):
            continue
        if not isinstance(limit, int) or limit > max_truncation:
            continue
        hits.append(hit)
    if not hits:
        return None
    hits.sort(
        key=lambda hit: (
            int(hit.get("min_full_marker_truncation", 10**9)),
            int(hit.get("marker_start", 10**9)),
            int(hit.get("surface_len", 10**9)),
        )
    )
    return hits[0]


def body_meta(selected_file: str) -> tuple[int, str]:
    body = (HERE / selected_file).read_bytes()
    return len(body), hashlib.sha256(body).hexdigest()


def exposure_key(rec: dict[str, Any]) -> tuple[int, int, int, int]:
    best = rec["response_native_best"]
    return (
        int(best.get("min_full_marker_truncation", 10**9)),
        int(best.get("marker_start", 10**9)),
        int(best.get("surface_len", 10**9)),
        int(rec.get("raw_len", 10**9)),
    )


def merge(base: dict[str, Any], row: dict[str, Any], hit: dict[str, Any]) -> None:
    model = row.get("model")
    if model and model not in base["response_native_models"]:
        base["response_native_models"].append(model)
    base["response_native_hits"].append(hit)
    base["response_native_total_model_hits"] += 1


def build(rows: list[dict[str, Any]], limit: int, max_truncation: int) -> list[dict[str, Any]]:
    best_by_file: dict[str, dict[str, Any]] = {}
    candidate_rows = []
    for row in rows:
        selected_file = row.get("selected_file")
        if not selected_file:
            continue
        hit = best_native_hit(row, max_truncation)
        if not hit:
            continue
        candidate_rows.append((row, hit))
        if selected_file not in best_by_file:
            body_len, sha = body_meta(str(selected_file))
            best_by_file[str(selected_file)] = {
                "label": row.get("label") or Path(str(selected_file)).name,
                "selected_file": selected_file,
                "rce_variant": row.get("rce_variant"),
                "loader_target": row.get("loader_target"),
                "body_len": body_len,
                "body_sha256": sha,
                "source_manifest": row.get("surface_source_manifest"),
                "raw_len": row.get("raw_len"),
                "response_native_best": hit,
                "response_native_models": [],
                "response_native_hits": [],
                "response_native_total_model_hits": 0,
            }
        current = best_by_file[str(selected_file)]
        if exposure_key({"response_native_best": hit, "raw_len": row.get("raw_len")}) < exposure_key(current):
            current["response_native_best"] = hit
            current["raw_len"] = row.get("raw_len")
        merge(current, row, hit)

    selected: list[dict[str, Any]] = []
    selected_files = set()
    required_models = sorted({row.get("model") for row, _hit in candidate_rows if row.get("model")})
    for model in required_models:
        candidates = [rec for rec in best_by_file.values() if model in rec["response_native_models"] and rec["selected_file"] not in selected_files]
        if not candidates:
            continue
        candidates.sort(key=lambda rec: (exposure_key(rec), -rec["response_native_total_model_hits"]))
        selected.append(candidates[0])
        selected_files.add(candidates[0]["selected_file"])

    remaining = [rec for rec in best_by_file.values() if rec["selected_file"] not in selected_files]
    remaining.sort(key=lambda rec: (exposure_key(rec), -rec["response_native_total_model_hits"]))
    for rec in remaining:
        if len(selected) >= limit:
            break
        selected.append(rec)
        selected_files.add(rec["selected_file"])

    for idx, rec in enumerate(selected, 1):
        rec["response_native_rank"] = idx
    return selected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="", help="response-surface results.jsonl")
    parser.add_argument("--limit", type=int, default=48)
    parser.add_argument("--max-truncation", type=int, default=512)
    args = parser.parse_args()

    input_path = Path(args.input) if args.input else latest("response-surface-output/*/results.jsonl")
    if not input_path.is_absolute():
        input_path = HERE / input_path
    selected = build(read_jsonl(input_path), args.limit, args.max_truncation)
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    payload_dir = out_dir / "payloads"
    payload_dir.mkdir(parents=True, exist_ok=True)

    for rec in selected:
        src = HERE / rec["selected_file"]
        dst = payload_dir / Path(rec["selected_file"]).name
        if not dst.exists():
            dst.write_bytes(src.read_bytes())
        rec["response_native_file"] = str(dst.relative_to(HERE))

    model_counts: dict[str, int] = {}
    surface_counts: dict[str, int] = {}
    trunc_counts: dict[str, int] = {}
    for rec in selected:
        for model in rec["response_native_models"]:
            model_counts[model] = model_counts.get(model, 0) + 1
        best = rec["response_native_best"]
        surface = str(best.get("surface"))
        surface_counts[surface] = surface_counts.get(surface, 0) + 1
        trunc = str(best.get("min_full_marker_truncation"))
        trunc_counts[trunc] = trunc_counts.get(trunc, 0) + 1

    manifest = {
        "source_results": str(input_path.relative_to(HERE)),
        "max_truncation": args.max_truncation,
        "selected_count": len(selected),
        "model_counts": model_counts,
        "surface_counts": surface_counts,
        "truncation_counts": trunc_counts,
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
