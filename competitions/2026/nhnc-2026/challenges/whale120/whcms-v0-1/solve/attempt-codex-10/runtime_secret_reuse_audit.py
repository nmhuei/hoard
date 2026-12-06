#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
OUT = CHAL / "solve/attempt-codex-10/runtime_secret_reuse_audit"


TARGET_NAMES = {
    "uov_private.json",
    "uov_public.bin",
    "signer_secret",
    "uov-selftest.log",
    "uov_meta.json",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def classify(path: Path) -> str:
    name = path.name
    if name == "uov_private.json":
        return "uov_private"
    if name == "uov_public.bin":
        return "uov_public"
    if name == "signer_secret":
        return "signer_secret"
    if name == "uov-selftest.log":
        return "uov_selftest"
    if name == "uov_meta.json":
        return "uov_meta"
    return "other"


def path_run_key(path: Path) -> str:
    rel = path.relative_to(CHAL)
    parts = rel.parts
    # Keep enough context to distinguish genuine fresh-run dirs while folding
    # files within the same runtime.
    for marker in ("run-0", "run-1", "run-2", "run-3", "run-4", "run0", "run1", "run2", "runtime", "run"):
        if marker in parts:
            idx = parts.index(marker)
            return "/".join(parts[: idx + 1])
    return "/".join(parts[:-1])


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    records = []
    for path in sorted((CHAL / "solve").rglob("*")):
        if not path.is_file() or path.name not in TARGET_NAMES:
            continue
        data = path.read_bytes()
        rec = {
            "kind": classify(path),
            "path": str(path.relative_to(CHAL)),
            "run_key": path_run_key(path),
            "size": len(data),
            "sha256": sha256(data),
        }
        if path.name == "signer_secret":
            rec["text"] = data.decode(errors="replace").strip()
        elif path.name == "uov-selftest.log":
            first = data.decode(errors="replace").splitlines()[:3]
            rec["first_lines"] = first
        records.append(rec)
    groups: dict[str, dict[str, list[dict]]] = {}
    for rec in records:
        groups.setdefault(rec["kind"], {}).setdefault(rec["sha256"], []).append(rec)
    kind_summary = {}
    duplicate_groups = {}
    for kind, by_hash in groups.items():
        kind_summary[kind] = {
            "file_count": sum(len(v) for v in by_hash.values()),
            "unique_hashes": len(by_hash),
            "duplicate_hashes": sum(1 for v in by_hash.values() if len(v) > 1),
        }
        duplicate_groups[kind] = [
            {
                "sha256": h,
                "count": len(v),
                "paths": [r["path"] for r in v[:20]],
                "run_keys": sorted(set(r["run_key"] for r in v))[:20],
            }
            for h, v in sorted(by_hash.items(), key=lambda item: (-len(item[1]), item[0]))
            if len(v) > 1
        ][:20]
    # Compare complete run directories where enough files exist.
    runs: dict[str, dict[str, str]] = {}
    for rec in records:
        runs.setdefault(rec["run_key"], {})[rec["kind"]] = rec["sha256"]
    complete_runs = {k: v for k, v in runs.items() if {"uov_private", "signer_secret"}.issubset(v)}
    complete_fingerprints: dict[str, list[str]] = {}
    for run, vals in complete_runs.items():
        fp = "|".join(f"{k}:{vals.get(k, '')}" for k in sorted(vals))
        complete_fingerprints.setdefault(sha256(fp.encode()), []).append(run)
    report = {
        "records": records,
        "kind_summary": kind_summary,
        "duplicate_groups": duplicate_groups,
        "complete_run_count": len(complete_runs),
        "complete_fingerprint_duplicates": [
            {"fingerprint": h, "count": len(v), "runs": v[:20]}
            for h, v in complete_fingerprints.items()
            if len(v) > 1
        ],
    }
    summary = {
        "kind_summary": kind_summary,
        "complete_run_count": len(complete_runs),
        "uov_private_duplicate_groups": duplicate_groups.get("uov_private", [])[:5],
        "signer_secret_duplicate_groups": duplicate_groups.get("signer_secret", [])[:5],
        "complete_fingerprint_duplicates": report["complete_fingerprint_duplicates"][:5],
        "conclusion": "Only duplicate hashes within copied/reused runtime dirs are useful; multiple unique hashes across fresh run-* samples means no static local secret/key reuse.",
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
