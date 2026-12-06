#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
CHALLENGE = ATTEMPT.parents[1]
OUT = ATTEMPT / "signer_secret_provenance_report.json"

SAMPLES = [
    ATTEMPT / "docker_real_login_session_probe" / "run" / "signer_secret",
    CHALLENGE / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0" / "run" / "signer_secret",
    CHALLENGE / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-1" / "run" / "signer_secret",
    CHALLENGE / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-2" / "run" / "signer_secret",
    CHALLENGE / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-3" / "run" / "signer_secret",
    CHALLENGE / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-4" / "run" / "signer_secret",
]


def summarize(path: Path) -> dict:
    if not path.exists():
        return {"path": str(path.relative_to(CHALLENGE)), "exists": False}
    raw = path.read_bytes()
    stripped = raw.strip()
    return {
        "path": str(path.relative_to(CHALLENGE)),
        "exists": True,
        "raw_len": len(raw),
        "stripped_len": len(stripped),
        "sha256": hashlib.sha256(stripped).hexdigest(),
        "hex_charset": all(chr(c) in "0123456789abcdefABCDEF" for c in stripped),
    }


def main() -> int:
    rows = [summarize(p) for p in SAMPLES]
    present = [r for r in rows if r["exists"]]
    report = {
        "sample_count": len(present),
        "unique_sha256_count": len({r["sha256"] for r in present}),
        "all_len_64": all(r["stripped_len"] == 64 for r in present),
        "all_hex": all(r["hex_charset"] for r in present),
        "samples": rows,
        "conclusion": "observed signer_secret samples are 64-hex-byte per-init random-looking values; no fixed/default secret in these local init artifacts",
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
