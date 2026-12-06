#!/usr/bin/env python3
"""POST a selected payload manifest to a live cucumber-farm instance."""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORACLE = HERE / "live_logic_bypass_oracle.py"


def load_oracle():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def latest_manifest() -> Path:
    paths = sorted((HERE / "selected-b64-payloads").glob("*/manifest.json"))
    if not paths:
        raise SystemExit("no selected manifest found; run select_fuzzer_payloads.py first")
    return paths[-1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--manifest", default="")
    parser.add_argument("--limit", type=int, default=96)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--marker", action="append", default=[], help="extra marker/nonce to stop on")
    args = parser.parse_args()

    oracle = load_oracle()
    markers = [oracle.FORGED_MARKER, oracle.RCE_NONCE] + args.marker
    manifest_path = Path(args.manifest) if args.manifest else latest_manifest()
    if not manifest_path.is_absolute():
        manifest_path = HERE / manifest_path
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    selected = manifest["selected"][: args.limit]

    if args.dry_run:
        print(json.dumps({"manifest": str(manifest_path), "count": len(selected), "first": selected[:5]}, indent=2))
        return 0

    run_dir = HERE / "live-manifest-output" / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    client = oracle.Client(args.base, run_dir, args.timeout)
    rows = []
    rows.append({"label": "state", "family": "session", "response": client.state(), "class": "session"})
    rows.append(
        oracle.run_probe(
            client,
            oracle.Probe(
                label="positive_sample_5_before_manifest",
                family="positive-control",
                body=oracle.sample_body(oracle.SAMPLES[5]),
                payload_path="README sample 5",
            ),
            markers,
        )
    )
    for idx, rec in enumerate(selected):
        payload_path = HERE / rec["selected_file"]
        body = payload_path.read_bytes()
        probe = oracle.Probe(
            label=f"manifest_{idx:03d}_{rec['loader_target']}_{rec['verifier_decoder']}__{rec['loader_decoder']}__{rec['label']}",
            family="manifest-b64-differential",
            body=body,
            payload_path=rec["selected_file"],
            note=json.dumps(
                {
                    "verifier": rec["verifier_decoder"],
                    "loader": rec["loader_decoder"],
                    "target": rec["loader_target"],
                    "source_label": rec["label"],
                },
                sort_keys=True,
            ),
        )
        row = oracle.run_probe(client, probe, markers)
        rows.append(row)
        preview = str(row.get("response", {}).get("body_preview", ""))
        if (
            row.get("body_contains_flag")
            or row.get("body_contains_rce_nonce")
            or row.get("body_contains_forged_marker")
            or any(marker in preview for marker in markers)
        ):
            break
    oracle.write_jsonl(run_dir / "results.jsonl", rows)
    summary = {"base": args.base, "manifest": str(manifest_path), "row_count": len(rows), "summary": oracle.summarize_rows(rows)}
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
