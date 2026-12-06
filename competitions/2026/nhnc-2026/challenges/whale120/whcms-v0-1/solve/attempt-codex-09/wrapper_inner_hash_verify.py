#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "wrapper_inner_hash_verify"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
WRAPPER_MAIN = ATTEMPT / "outer_wrapper_controlflow_audit" / "main_pdf.txt"


def fnv1a64(data: bytes) -> tuple[int, int]:
    h = 0xCBF29CE484222325
    prime = 0x100000001B3
    last_pre_mul = h
    for b in data:
        last_pre_mul = h ^ b
        h = (last_pre_mul * prime) & 0xFFFFFFFFFFFFFFFF
    return h, last_pre_mul


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    data = INNER.read_bytes()
    wrapper_text = WRAPPER_MAIN.read_text() if WRAPPER_MAIN.exists() else ""
    constants = sorted(set(re.findall(r"0x[0-9a-f]{8,16}", wrapper_text)))
    expected_len_seen = "0x13f00" in wrapper_text
    expected_hash = 0xD6BB0454C97C80E4
    actual_hash, actual_pre_mul = fnv1a64(data)
    summary = {
        "inner": str(INNER.relative_to(CHAL)),
        "inner_size": len(data),
        "inner_magic": data[:4].hex(),
        "wrapper_expected_size_0x13f00_seen": expected_len_seen,
        "fnv1a64_inner": f"{actual_hash:#018x}",
        "fnv1a64_inner_last_pre_multiply_state": f"{actual_pre_mul:#018x}",
        "wrapper_expected_fnv": f"{expected_hash:#018x}",
        "final_hash_matches_wrapper_check": actual_hash == expected_hash,
        "last_pre_multiply_matches_wrapper_check": actual_pre_mul == expected_hash,
        "wrapper_constants_tail": constants[-20:],
        "high_signal_terms_in_inner": {
            term: data.lower().count(term.encode())
            for term in ["nhnc", "flag", "/flag", "readflag", "/readflag", "debug", "cmd", "shell"]
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
