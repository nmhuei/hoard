#!/usr/bin/env python3
"""Measure whether accepted RCE payloads expose marker text early enough.

This intentionally unpickles generated payloads. It is a sandbox-only harness
for the already-generated live queues: decode attacker bytes under modeled
verify/load parser bugs, execute them locally, then emulate the server response
surfaces that the live runner can observe.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
import pickle
import re
import signal
import time
from pathlib import Path
from typing import Any

import parser_model_acceptance_audit as audit

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "response-surface-output"
MARKER_RE = re.compile(r"(NHNC\{[^}\s]{0,200}\}|CDX04_[A-Z0-9_]{8,})")
DEFAULT_TRUNCATIONS = [96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048, 4096]
PROBE_NAMES = ["codex04_rce_probe.txt"]
TMP_PROBE = Path("/tmp/codex04_rce_probe.txt")


class Timeout(Exception):
    pass


def latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def default_manifests() -> list[Path]:
    patterns = [
        "first-strike-payloads/*/manifest.json",
        "state-compatible-payloads/*/manifest.json",
    ]
    paths = [latest(pattern) for pattern in patterns]
    return [path for path in paths if path is not None]


def load_manifest_rows(paths: list[Path], limit_per_manifest: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen = set()
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        for rec in data.get("selected", [])[:limit_per_manifest]:
            selected_file = rec.get("selected_file")
            if not selected_file or selected_file in seen:
                continue
            seen.add(selected_file)
            item = dict(rec)
            item["surface_source_manifest"] = str(path.relative_to(HERE))
            rows.append(item)
    return rows


def body_for(rec: dict[str, Any]) -> bytes | None:
    selected_file = rec.get("selected_file")
    if not isinstance(selected_file, str):
        return None
    path = HERE / selected_file
    if not path.exists():
        return None
    return path.read_bytes()


def accepted_raws(rec: dict[str, Any], body: bytes) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    seen = set()
    for name, fn in audit.MODELS.items():
        raw = fn(body)
        if audit.attacker_raw(raw):
            digest = hashlib.sha256(raw).hexdigest()
            if (name, digest) not in seen:
                seen.add((name, digest))
                hits.append({"model": name, "raw": raw, "raw_sha256": digest, "raw_len": len(raw)})
    for name, fn in audit.REC_MODELS.items():
        raw = fn(rec, body)
        if audit.attacker_raw(raw):
            digest = hashlib.sha256(raw).hexdigest()
            if (name, digest) not in seen:
                seen.add((name, digest))
                hits.append({"model": name, "raw": raw, "raw_sha256": digest, "raw_len": len(raw)})
    return hits


def json_text(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, default=str)


@contextlib.contextmanager
def cwd(path: Path):
    old = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


@contextlib.contextmanager
def alarm(seconds: int):
    def handler(_signum, _frame):
        raise Timeout(f"unpickle exceeded {seconds}s")

    old = signal.signal(signal.SIGALRM, handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


def clean_probe_files(work_dir: Path) -> None:
    for name in PROBE_NAMES:
        with contextlib.suppress(FileNotFoundError):
            (work_dir / name).unlink()
    with contextlib.suppress(FileNotFoundError):
        TMP_PROBE.unlink()


def read_probe_files(work_dir: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for name in PROBE_NAMES:
        path = work_dir / name
        if path.exists():
            out[str(path.relative_to(HERE))] = path.read_text(encoding="utf-8", errors="replace")
    if TMP_PROBE.exists():
        out[str(TMP_PROBE)] = TMP_PROBE.read_text(encoding="utf-8", errors="replace")
    return out


def execute_raw(raw: bytes, work_dir: Path, timeout: int) -> dict[str, Any]:
    clean_probe_files(work_dir)
    result: Any = None
    exc_text = ""
    status = "returned"
    with cwd(work_dir):
        try:
            with alarm(timeout):
                result = pickle.loads(raw)
        except Exception as exc:  # noqa: BLE001 - exception text is the surface under test.
            status = "exception"
            exc_text = f"{type(exc).__name__}: {exc}"
    probes = read_probe_files(work_dir)
    surfaces: dict[str, str] = {}
    if status == "exception":
        surfaces["error_json"] = json_text({"error": exc_text, "actionToken": "surface-token"})
    elif isinstance(result, dict):
        obj = dict(result)
        obj.setdefault("actionToken", "surface-token")
        surfaces["state_json"] = json_text(obj)
        surfaces["message_json_repr"] = json_text({"message": repr(result), "actionToken": "surface-token"})
    else:
        surfaces["message_json_repr"] = json_text({"message": repr(result), "actionToken": "surface-token"})
        surfaces["message_json_str"] = json_text({"message": str(result), "actionToken": "surface-token"})
    for name, text in probes.items():
        surfaces[f"probe_file:{name}"] = text
    return {
        "status": status,
        "result_type": type(result).__name__ if status == "returned" else "",
        "exception": exc_text,
        "surface_lengths": {key: len(value.encode("utf-8", "replace")) for key, value in surfaces.items()},
        "surfaces": surfaces,
    }


def marker_positions(text: str, markers: list[str]) -> list[dict[str, Any]]:
    hits = []
    for marker in markers:
        start = text.find(marker)
        if start >= 0:
            hits.append({"marker": marker, "start": start, "end": start + len(marker), "kind": "explicit"})
    for match in MARKER_RE.finditer(text):
        hits.append({"marker": match.group(1), "start": match.start(1), "end": match.end(1), "kind": "regex"})
    deduped = []
    seen = set()
    for hit in hits:
        key = (hit["marker"], hit["start"], hit["end"])
        if key not in seen:
            seen.add(key)
            deduped.append(hit)
    return sorted(deduped, key=lambda h: (h["start"], h["end"]))


def exposure_for(surfaces: dict[str, str], truncations: list[int], markers: list[str]) -> dict[str, Any]:
    best: dict[str, Any] | None = None
    surface_hits = []
    for name, text in surfaces.items():
        hits = marker_positions(text, markers)
        if not hits:
            continue
        first = hits[0]
        visible_limits = [limit for limit in truncations if first["end"] <= limit]
        min_limit = visible_limits[0] if visible_limits else None
        item = {
            "surface": name,
            "first_marker": first["marker"],
            "marker_start": first["start"],
            "marker_end": first["end"],
            "min_full_marker_truncation": min_limit,
            "surface_len": len(text.encode("utf-8", "replace")),
            "preview": text[:240],
        }
        surface_hits.append(item)
        if best is None:
            best = item
        else:
            best_limit = best["min_full_marker_truncation"] or 10**9
            item_limit = min_limit or 10**9
            if (item_limit, item["marker_start"], item["surface_len"]) < (
                best_limit,
                best["marker_start"],
                best["surface_len"],
            ):
                best = item
    return {"best": best, "surface_hits": surface_hits}


def summarize(records: list[dict[str, Any]], truncations: list[int]) -> dict[str, Any]:
    by_model: dict[str, dict[str, int]] = {}
    by_manifest: dict[str, dict[str, int]] = {}
    by_variant: dict[str, dict[str, int]] = {}
    trunc_counts = {str(limit): 0 for limit in truncations}
    no_marker = 0
    for row in records:
        best = row.get("best_exposure")
        model = row.get("model", "")
        manifest = row.get("surface_source_manifest", "")
        variant = row.get("rce_variant") or row.get("loader_target") or ""
        for bucket, key in ((by_model, model), (by_manifest, manifest), (by_variant, str(variant))):
            bucket.setdefault(key, {"total": 0, "visible_256": 0, "visible_512": 0, "no_marker": 0})
            bucket[key]["total"] += 1
        if not best:
            no_marker += 1
            by_model[model]["no_marker"] += 1
            by_manifest[manifest]["no_marker"] += 1
            by_variant[str(variant)]["no_marker"] += 1
            continue
        min_limit = best.get("min_full_marker_truncation")
        for limit in truncations:
            if min_limit is not None and min_limit <= limit:
                trunc_counts[str(limit)] += 1
        if min_limit is not None and min_limit <= 256:
            by_model[model]["visible_256"] += 1
            by_manifest[manifest]["visible_256"] += 1
            by_variant[str(variant)]["visible_256"] += 1
        if min_limit is not None and min_limit <= 512:
            by_model[model]["visible_512"] += 1
            by_manifest[manifest]["visible_512"] += 1
            by_variant[str(variant)]["visible_512"] += 1
    top_variants = sorted(by_variant.items(), key=lambda kv: (-kv[1]["visible_256"], -kv[1]["visible_512"], kv[0]))[:20]
    return {
        "records": len(records),
        "no_marker_records": no_marker,
        "visible_by_truncation": trunc_counts,
        "by_model": by_model,
        "by_manifest": by_manifest,
        "top_variants": dict(top_variants),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", action="append", default=[], help="manifest path relative to attempt dir")
    parser.add_argument("--limit-per-manifest", type=int, default=48)
    parser.add_argument("--max-executions", type=int, default=140)
    parser.add_argument("--timeout", type=int, default=6)
    parser.add_argument("--marker", action="append", default=[])
    parser.add_argument("--truncation", type=int, action="append", default=[])
    args = parser.parse_args()

    if os.environ.get("CODEX04_ALLOW_LOCAL_PICKLE_SELFTEST") != "1":
        raise SystemExit("refusing to unpickle without CODEX04_ALLOW_LOCAL_PICKLE_SELFTEST=1")

    manifest_paths = [Path(m) for m in args.manifest] if args.manifest else default_manifests()
    manifest_paths = [p if p.is_absolute() else HERE / p for p in manifest_paths]
    truncations = sorted(args.truncation or DEFAULT_TRUNCATIONS)
    markers = list(args.marker)
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    work_dir = out_dir / "work"
    work_dir.mkdir(parents=True, exist_ok=True)

    rows = load_manifest_rows(manifest_paths, args.limit_per_manifest)
    execution_cache: dict[str, dict[str, Any]] = {}
    results: list[dict[str, Any]] = []
    for rec in rows:
        body = body_for(rec)
        if body is None:
            continue
        for hit in accepted_raws(rec, body):
            if len(results) >= args.max_executions:
                break
            raw_sha = hit["raw_sha256"]
            if raw_sha not in execution_cache:
                execution_cache[raw_sha] = execute_raw(hit["raw"], work_dir, args.timeout)
            execution = execution_cache[raw_sha]
            exposure = exposure_for(execution["surfaces"], truncations, markers)
            result = {
                "model": hit["model"],
                "raw_sha256": raw_sha,
                "raw_len": hit["raw_len"],
                "label": rec.get("label"),
                "selected_file": rec.get("selected_file"),
                "rce_variant": rec.get("rce_variant"),
                "loader_target": rec.get("loader_target"),
                "surface_source_manifest": rec.get("surface_source_manifest"),
                "body_len": rec.get("body_len", len(body)),
                "status": execution["status"],
                "result_type": execution["result_type"],
                "exception": execution["exception"][:500],
                "surface_lengths": execution["surface_lengths"],
                "best_exposure": exposure["best"],
                "surface_hits": exposure["surface_hits"],
            }
            results.append(result)
        if len(results) >= args.max_executions:
            break

    summary = {
        "manifests": [str(path.relative_to(HERE)) for path in manifest_paths],
        "limit_per_manifest": args.limit_per_manifest,
        "max_executions": args.max_executions,
        "raw_execution_count": len(execution_cache),
        "truncations": truncations,
        "summary": summarize(results, truncations),
    }
    (out_dir / "results.jsonl").write_text(
        "\n".join(json.dumps(row, ensure_ascii=False, sort_keys=True) for row in results) + ("\n" if results else ""),
        encoding="utf-8",
    )
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if results and summary["summary"]["no_marker_records"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
