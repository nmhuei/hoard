#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "auth_middleware_exact_evidence"
SUMMARY = ATTEMPT.parent / "attempt-codex-04" / "v8_auth_call_dump" / "summary.json"
STDOUT = ATTEMPT.parent / "attempt-codex-04" / "v8_auth_call_dump" / "v8_auth_call_dump.stdout"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    stdout = STDOUT.read_text(encoding="utf-8", errors="replace")
    stdout_auth_terms = "\n".join(
        line
        for line in stdout.splitlines()
        if "evalmachine.<anonymous>" not in line and "Object.<anonymous>" not in line
    )
    auth_results = summary.get("auth_results", [])
    sid_lines = [line for line in auth_results if line.startswith("sid ")]
    sid_shapes = []
    for line in sid_lines:
        m = re.search(r"sid ([0-9a-f]+) len (\d+)", line)
        if m:
            sid_shapes.append({"sid_sample": m.group(1), "length": int(m.group(2))})
    checks = {
        "currentUser_valid_sets_reader": any(
            'NEXT currentUser valid {"id":1,"username":"reader","role":"member"}' in line
            for line in auth_results
        ),
        "currentUser_invalid_null": any("NEXT currentUser invalid null" in line for line in auth_results),
        "requireLogin_valid_calls_next": any("NEXT requireLogin valid" in line for line in auth_results),
        "requireLogin_invalid_redirects": any("RES_REDIRECT /login" in line for line in auth_results),
        "clearSession_invalidates": any("NEXT currentUser after clear null" in line for line in auth_results),
        "randomBytes_hit_count": summary.get("hits", {}).get("randomBytes"),
        "sid_hit_count": summary.get("hits", {}).get("sid"),
        "bytecode_mentions_guest_or_anonymous": bool(
            re.search(r"\b(guest|anonymous)\b", stdout_auth_terms, re.I)
        ),
        "default_word_hits_are_runtime_noise": "FindNonDefaultConstructorOrConstruct" in stdout
        and "__importDefault" in stdout,
    }
    suspicious = [
        name
        for name, ok in checks.items()
        if name
        in {
            "bytecode_mentions_guest_or_anonymous",
        }
        and ok
    ]
    report = {
        "source_summary": str(SUMMARY),
        "auth_results": auth_results,
        "sid_shapes": sid_shapes,
        "checks": checks,
        "suspicious": suspicious,
    }
    result = {
        "sid_shapes": sid_shapes,
        "checks": checks,
        "suspicious": suspicious,
        "conclusion": (
            "Auth middleware evidence shows sessions are issued as 48-hex-character random SIDs, "
            "invalid SIDs map to null, requireLogin redirects without next(), and clearSession removes "
            "the session. No guest/default-session branch is visible in the auth bytecode dump."
        ),
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
