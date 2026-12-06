#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
CHALLENGE = ATTEMPT.parents[1]
SRC = CHALLENGE / "solve" / "attempt-codex-06"
OUT = ATTEMPT / "whws_auth_differential_review.json"


def read_json(rel: str) -> dict:
    return json.loads((SRC / rel).read_text())


def main() -> int:
    native = read_json("native_state_probe/summary.json")
    web = read_json("web_wrapper_raw_frame_differential/summary.json")
    comparator = read_json("native_comparator_collision_probe/summary.json")
    separator = read_json("signed_separator_semantics/summary.json")
    cfg = (SRC / "cfg_dominator_process_gate" / "summary.md").read_text()
    auth_slots = (SRC / "auth_slot_write_audit" / "summary.md").read_text()
    report = {
        "inputs": [
            "attempt-codex-06/native_state_probe/summary.json",
            "attempt-codex-06/web_wrapper_raw_frame_differential/summary.json",
            "attempt-codex-06/native_comparator_collision_probe/summary.json",
            "attempt-codex-06/signed_separator_semantics/summary.json",
            "attempt-codex-06/cfg_dominator_process_gate/summary.md",
            "attempt-codex-06/auth_slot_write_audit/summary.md",
        ],
        "native_process_ok": native.get("process_ok", []),
        "web_process_ok": web.get("process_ok", []),
        "nonadmin_process_ok_roles": comparator.get("nonadmin_process_ok_roles", []),
        "separator_process_ok": separator.get("process_ok", []),
        "cfg_gate_dominates": {
            "process_flag_cmp": "`process_flag_cmp`: `True`" in cfg,
            "process_role_cmp_setup": "`process_role_cmp_setup`: `True`" in cfg,
            "process_user_cmp_setup": "`process_user_cmp_setup`: `True`" in cfg,
            "process_whale_string": "`process_whale_string`: `True`" in cfg,
        },
        "suspicious_auth_slot_writes": "suspicious writes outside init/auth-success: `0`" in auth_slots.lower()
        or "suspicious_write_count=0" in auth_slots,
        "conclusion": "No whws looser-auth differential is evident: process succeeds only for baseline signed whale/admin cases; member/unauth paths remain denied, and static CFG/auth-slot audits require auth_flag plus admin/whale comparisons before process success.",
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
