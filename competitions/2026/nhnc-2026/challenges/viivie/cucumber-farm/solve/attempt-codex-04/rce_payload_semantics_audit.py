#!/usr/bin/env python3
"""Statically audit generated RCE payload semantics without executing pickles."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import pickletools
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
COVERAGE = HERE / "parser_bug_model_coverage.py"
OUT = HERE / "rce-payload-semantics-output"


def load_coverage():
    spec = importlib.util.spec_from_file_location("parser_bug_model_coverage", COVERAGE)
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


def manifests() -> list[Path]:
    return [
        latest("coverage-guided-queue-payloads/*/manifest.json"),
        latest("priority-live-queue-payloads/*/manifest.json"),
        latest("selected-rce-variant-payloads/*/manifest.json"),
        latest("inner-unicode-boundary-payloads/*/manifest.json"),
        latest("outer-hex-differential-payloads/*/manifest.json"),
        latest("text-outer-normalization-payloads/*/manifest.json"),
        latest("digest-truncation-payloads/*/manifest.json"),
    ]


def decode_rce_pickles(body: bytes, coverage_mod) -> list[dict]:
    out = []
    seen = set()
    for model, inners in coverage_mod.outer_candidates(body).items():
        for inner in inners:
            if len(inner) < 64:
                continue
            try:
                decoded = base64.b64decode(inner[:-64])
            except Exception:
                continue
            if not (b"CDX04" in decoded or b"/flag" in decoded or b"codex04_rce_probe" in decoded):
                continue
            digest = hashlib.sha256(decoded).hexdigest()
            if digest in seen:
                continue
            seen.add(digest)
            out.append({"model": model, "pickle": decoded, "pickle_sha256": digest})
    return out


def disassemble_summary(payload: bytes) -> dict:
    op_counts: dict[str, int] = {}
    globals_seen = []
    error = ""
    try:
        for op, arg, pos in pickletools.genops(payload):
            op_counts[op.name] = op_counts.get(op.name, 0) + 1
            if op.name in {"GLOBAL", "STACK_GLOBAL"}:
                globals_seen.append({"pos": pos, "op": op.name, "arg": repr(arg)})
    except Exception as exc:
        error = type(exc).__name__ + ":" + str(exc)
    return {
        "pickle_len": len(payload),
        "op_counts": op_counts,
        "globals_seen": globals_seen[:20],
        "contains_eval": b"eval" in payload,
        "contains_subprocess": b"subprocess" in payload or b"getoutput" in payload or b"check_output" in payload,
        "contains_os_system": b"os.system" in payload or b"system" in payload,
        "contains_flag_read": b"/flag" in payload or b"cat /flag" in payload,
        "contains_probe_write": b"codex04_rce_probe.txt" in payload,
        "contains_multi_write": b"CDX04_MULTI_WRITE" in payload or b"/var/www/html/codex04_rce_probe.txt" in payload,
        "contains_nonce": b"CDX04_VERIFY" in payload,
        "dis_error": error,
    }


def main() -> int:
    coverage_mod = load_coverage()
    rows = []
    for manifest_path in manifests():
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        for rec in data.get("selected", []):
            if "rce" not in str(rec.get("loader_target", "")).lower() and "rce" not in str(rec.get("rce_variant", "")).lower():
                continue
            payload_path = HERE / rec["selected_file"]
            if not payload_path.exists():
                continue
            decoded_pickles = decode_rce_pickles(payload_path.read_bytes(), coverage_mod)
            if not decoded_pickles:
                continue
            summaries = []
            for item in decoded_pickles[:6]:
                summary = disassemble_summary(item["pickle"])
                summary["model"] = item["model"]
                summary["pickle_sha256"] = item["pickle_sha256"]
                summaries.append(summary)
            rows.append(
                {
                    "source_manifest": str(manifest_path.relative_to(HERE)),
                    "selected_file": rec["selected_file"],
                    "loader_target": rec.get("loader_target"),
                    "rce_variant": rec.get("rce_variant", ""),
                    "decoded_rce_pickle_count": len(decoded_pickles),
                    "summaries": summaries,
                }
            )

    ok_rows = [
        row for row in rows
        if any(
            (s["contains_eval"] or s["contains_subprocess"] or s["contains_os_system"])
            and s["contains_flag_read"]
            and s["contains_nonce"]
            for s in row["summaries"]
        )
    ]
    multi_rows = [
        row for row in rows
        if any(s["contains_multi_write"] for s in row["summaries"])
    ]
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "manifest_sources": [str(p.relative_to(HERE)) for p in manifests()],
        "row_count": len(rows),
        "semantic_ok_count": len(ok_rows),
        "multi_write_count": len(multi_rows),
        "rows": rows[:300],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# rce_payload_semantics_audit",
        "",
        f"row_count: {len(rows)}",
        f"semantic_ok_count: {len(ok_rows)}",
        f"multi_write_count: {len(multi_rows)}",
        "",
    ]
    for row in rows[:120]:
        first = row["summaries"][0]
        lines.append(
            f"- file=`{row['selected_file']}` variant=`{row['rce_variant']}` "
            f"eval={first['contains_eval']} subprocess={first['contains_subprocess']} "
            f"os_system={first['contains_os_system']} flag={first['contains_flag_read']} "
            f"probe={first['contains_probe_write']} multi={first['contains_multi_write']} "
            f"ops={first['op_counts']}"
        )
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if ok_rows else 1


if __name__ == "__main__":
    raise SystemExit(main())
