#!/usr/bin/env python3
"""Live diagnostics for deterministic save MAC vs allow-list/token behavior.

This is not key recovery. It uses the challenge service as an oracle:

1. Load the same known-valid sample twice.
2. Save immediately after each load.
3. Decode returned .bak bodies and compare raw pickle hashes and digest tails.
4. Replay one returned save twice.

If identical pickle bytes get different digest tails, the verifier may be using
an allow-list or non-deterministic token rather than a deterministic MAC. If the
same pickle/digest remains stable, the verify-bypass lane is still the right
live target.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORACLE = HERE / "live_logic_bypass_oracle.py"
OUT_ROOT = HERE / "mac-determinism-output"


def load_oracle():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def decode_save_body(body: bytes) -> dict:
    rec: dict[str, object] = {
        "outer_len": len(body),
        "outer_sha256": hashlib.sha256(body).hexdigest(),
    }
    stripped = body.strip()
    try:
        inner = binascii.unhexlify(stripped)
        rec["inner_len"] = len(inner)
        rec["inner_sha256"] = hashlib.sha256(inner).hexdigest()
    except Exception as exc:
        rec["decode_error"] = f"outer_hex:{type(exc).__name__}:{exc}"
        return rec
    if len(inner) < 64:
        rec["decode_error"] = "inner_too_short_for_digest"
        return rec
    b64ish, digest = inner[:-64], inner[-64:]
    rec["digest_text"] = digest.decode("ascii", "replace")
    rec["digest_len"] = len(digest)
    rec["b64ish_len"] = len(b64ish)
    rec["b64ish_sha256"] = hashlib.sha256(b64ish).hexdigest()
    try:
        raw = base64.b64decode(b64ish, validate=True)
        rec["pickle_len"] = len(raw)
        rec["pickle_sha256"] = hashlib.sha256(raw).hexdigest()
    except Exception as exc:
        rec["pickle_decode_error"] = f"base64:{type(exc).__name__}:{exc}"
    return rec


def classify_load_json(resp: dict) -> str:
    parsed = resp.get("json")
    if isinstance(parsed, dict):
        if "error" in parsed:
            return "error:" + str(parsed.get("error"))
        if "state" in parsed or "cucumbers" in parsed or "upgrades" in parsed:
            return "state-model"
        if "message" in parsed:
            return "message:" + str(parsed.get("message"))
        return "json:" + ",".join(sorted(parsed.keys()))
    if resp.get("error"):
        return "transport:" + str(resp.get("error"))
    return f"raw:{resp.get('status')}:len={resp.get('body_len')}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    oracle = load_oracle()
    run_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)

    plan = [
        "GET /api/state",
        "POST /api/load README sample 5",
        "POST /api/save after sample load",
        "POST /api/load README sample 5 again",
        "POST /api/save after second sample load",
        "POST /api/save immediately again",
        "POST /api/load returned save A twice",
    ]
    if args.dry_run:
        print(json.dumps({"base": args.base, "plan": plan}, indent=2))
        return 0

    client = oracle.Client(args.base, run_dir, args.timeout)
    rows: list[dict] = []
    try:
        rows.append({"label": "state", "response": client.state()})
    except Exception as exc:
        summary = {
            "base": args.base,
            "error": f"state_failed:{type(exc).__name__}:{exc}",
            "plan": plan,
        }
        (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
        return 2

    sample_body = oracle.sample_body(oracle.SAMPLES[5])
    rec, _ = client.load(sample_body, "load-sample5-a")
    rows.append({"label": "load_sample5_a", "class": classify_load_json(rec), "response": rec})
    save_a_resp, save_a_body = client.save()
    rows.append({"label": "save_a", "response": save_a_resp, "decoded": decode_save_body(save_a_body)})

    rec, _ = client.load(sample_body, "load-sample5-b")
    rows.append({"label": "load_sample5_b", "class": classify_load_json(rec), "response": rec})
    save_b_resp, save_b_body = client.save()
    rows.append({"label": "save_b", "response": save_b_resp, "decoded": decode_save_body(save_b_body)})
    save_c_resp, save_c_body = client.save()
    rows.append({"label": "save_c", "response": save_c_resp, "decoded": decode_save_body(save_c_body)})

    for idx in range(2):
        rec, _ = client.load(save_a_body, f"replay-save-a-{idx}")
        rows.append({"label": f"replay_save_a_{idx}", "class": classify_load_json(rec), "response": rec})

    saves = [row for row in rows if row.get("label") in {"save_a", "save_b", "save_c"}]
    decoded = [row.get("decoded", {}) for row in saves]
    pickle_to_digests: dict[str, list[str]] = {}
    for item in decoded:
        psha = item.get("pickle_sha256")
        digest = item.get("digest_text")
        if isinstance(psha, str) and isinstance(digest, str):
            pickle_to_digests.setdefault(psha, []).append(digest)
    summary = {
        "base": args.base,
        "row_count": len(rows),
        "load_classes": {row["label"]: row.get("class") for row in rows if "class" in row},
        "save_decoded": decoded,
        "pickle_to_unique_digest_counts": {k: len(set(v)) for k, v in pickle_to_digests.items()},
        "same_outer_save_a_b": save_a_body == save_b_body,
        "same_outer_save_b_c": save_b_body == save_c_body,
    }
    with (run_dir / "results.jsonl").open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
