#!/usr/bin/env python3
"""Build a replay manifest from the local response-surface audit."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "surface-safe-payloads"


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no path matches {pattern}")
    return paths[-1]


def latest_results() -> Path:
    return latest("response-surface-output/*/results.jsonl")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def body_sha(selected_file: str) -> tuple[int, str]:
    body = (HERE / selected_file).read_bytes()
    return len(body), hashlib.sha256(body).hexdigest()


def exposure_key(row: dict[str, Any]) -> tuple[int, int, int, int]:
    best = row.get("best_exposure") or {}
    min_limit = best.get("min_full_marker_truncation")
    marker_start = best.get("marker_start")
    surface_len = best.get("surface_len")
    raw_len = row.get("raw_len")
    return (
        int(min_limit) if isinstance(min_limit, int) else 10**9,
        int(marker_start) if isinstance(marker_start, int) else 10**9,
        int(surface_len) if isinstance(surface_len, int) else 10**9,
        int(raw_len) if isinstance(raw_len, int) else 10**9,
    )


def family_for(row: dict[str, Any]) -> str:
    src = str(row.get("surface_source_manifest", ""))
    if "first-strike" in src:
        return "first_strike"
    if "state-compatible" in src:
        return "state_compatible"
    return src.split("/", 1)[0] or "unknown"


def merge_row(base: dict[str, Any], row: dict[str, Any]) -> None:
    model = row.get("model")
    if model and model not in base["surface_models"]:
        base["surface_models"].append(model)
    hit = row.get("best_exposure")
    if hit:
        base["surface_hits"].append(hit)
    base["surface_total_model_hits"] += 1


def build(rows: list[dict[str, Any]], limit: int, max_truncation: int) -> list[dict[str, Any]]:
    viable = [
        row
        for row in rows
        if row.get("selected_file")
        and row.get("best_exposure")
        and isinstance(row["best_exposure"].get("min_full_marker_truncation"), int)
        and row["best_exposure"]["min_full_marker_truncation"] <= max_truncation
    ]
    viable.sort(key=exposure_key)

    best_by_file: dict[str, dict[str, Any]] = {}
    for row in viable:
        selected_file = str(row["selected_file"])
        if selected_file not in best_by_file:
            body_len, sha = body_sha(selected_file)
            best_by_file[selected_file] = {
                "label": row.get("label") or Path(selected_file).name,
                "selected_file": selected_file,
                "rce_variant": row.get("rce_variant"),
                "loader_target": row.get("loader_target"),
                "body_len": body_len,
                "body_sha256": sha,
                "source_manifest": row.get("surface_source_manifest"),
                "surface_family": family_for(row),
                "surface_models": [],
                "surface_hits": [],
                "surface_best": row.get("best_exposure"),
                "surface_best_key": list(exposure_key(row)),
                "surface_total_model_hits": 0,
            }
        merge_row(best_by_file[selected_file], row)

    selected: list[dict[str, Any]] = []
    selected_files = set()
    required_models = sorted({row.get("model") for row in viable if row.get("model")})
    for model in required_models:
        candidates = [rec for rec in best_by_file.values() if model in rec["surface_models"] and rec["selected_file"] not in selected_files]
        if not candidates:
            continue
        candidates.sort(key=lambda rec: (rec["surface_best_key"], -rec["surface_total_model_hits"]))
        selected.append(candidates[0])
        selected_files.add(candidates[0]["selected_file"])

    remaining = [rec for rec in best_by_file.values() if rec["selected_file"] not in selected_files]
    remaining.sort(key=lambda rec: (rec["surface_best_key"], -rec["surface_total_model_hits"]))
    for rec in remaining:
        if len(selected) >= limit:
            break
        selected.append(rec)
        selected_files.add(rec["selected_file"])

    for idx, rec in enumerate(selected, 1):
        rec["surface_safe_rank"] = idx
    return selected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="", help="response-surface results.jsonl")
    parser.add_argument("--limit", type=int, default=48)
    parser.add_argument("--max-truncation", type=int, default=256)
    args = parser.parse_args()

    input_path = Path(args.input) if args.input else latest_results()
    if not input_path.is_absolute():
        input_path = HERE / input_path
    rows = read_jsonl(input_path)
    selected = build(rows, args.limit, args.max_truncation)
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    payload_dir = out_dir / "payloads"
    payload_dir.mkdir(parents=True, exist_ok=True)

    for rec in selected:
        src = HERE / rec["selected_file"]
        dst = payload_dir / Path(rec["selected_file"]).name
        if not dst.exists():
            dst.write_bytes(src.read_bytes())
        rec["surface_safe_file"] = str(dst.relative_to(HERE))

    model_counts: dict[str, int] = {}
    trunc_counts: dict[str, int] = {}
    for rec in selected:
        for model in rec["surface_models"]:
            model_counts[model] = model_counts.get(model, 0) + 1
        best = rec.get("surface_best") or {}
        trunc = str(best.get("min_full_marker_truncation"))
        trunc_counts[trunc] = trunc_counts.get(trunc, 0) + 1

    manifest = {
        "source_results": str(input_path.relative_to(HERE)),
        "max_truncation": args.max_truncation,
        "candidate_count": len({row.get("selected_file") for row in rows if row.get("selected_file")}),
        "selected_count": len(selected),
        "model_counts": model_counts,
        "truncation_counts": trunc_counts,
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
