#!/usr/bin/env python3
"""Reproduce the artifact audit, not a successful parameter recovery.

Reads only observations.json, writes verification.md, and exits 2 because no
parameter vector has been derived. It deliberately does not invent solution.json.
Uses only the Python standard library and requires no arguments or prompts.
"""

import hashlib
import json
from pathlib import Path
import re


def main():
    directory = Path(__file__).resolve().parent
    raw = (directory / "observations.json").read_bytes()
    data = json.loads(raw)
    observations = data["primary_observations"]
    targets = data["target_blocks"]
    if len(observations) != 9 or len(targets) != 3:
        raise ValueError("Expected nine observations and three target blocks")

    def block(value):
        if not isinstance(value, str) or re.fullmatch(r"[0-9a-fA-F]{32}", value) is None:
            raise ValueError("Each vector must contain exactly 32 hexadecimal characters")
        result = bytes.fromhex(value)
        if len(result) != 16 or not all(0 <= b < 256 for b in result):
            raise ValueError("Vector length or byte bound failure")
        return result

    rows = []
    collisions = []
    for number, observation in enumerate(observations, 1):
        block(observation["input"])
        nominal = block(observation["nominal"])
        perturbed = block(observation["perturbed"])
        delta = bytes(a ^ b for a, b in zip(nominal, perturbed))
        equal = [i for i, value in enumerate(delta) if value == 0]
        rows.append(
            f"| {number} | `{delta.hex()}` | {16 - len(equal)} | "
            f"{', '.join(map(str, equal)) or 'none'} |"
        )
        collisions.extend((number, i, nominal[i]) for i in equal)
    for target in targets:
        block(target)

    lines = [
        "# Verification report",
        "",
        "Status: **unresolved; no parameter vector k recovered**. This report is an",
        "artifact audit, not a proof that the nominal AES equations are unsatisfiable.",
        "`reproduce.py` reproduces this audit and exits 2 to signal incomplete recovery.",
        "No `solution.json` is generated because no verified value can be supplied.",
        "",
        f"Input SHA-256: `{hashlib.sha256(raw).hexdigest()}`.",
        "",
        "## Representation and bounds",
        "",
        "PASS: nine primary observations and three target blocks are present.",
        "PASS: all 30 supplied vectors are exactly 16 bytes (32 hexadecimal characters).",
        "PASS: every supplied byte satisfies 0 <= value < 256.",
        "NOT CHECKED: the 16 unknown bytes k_i and their bounds 0 <= k_i < 256,",
        "because no candidate k has been derived. The key domain contains 2^128 vectors.",
        "",
        "## Output difference check",
        "",
        "The following deltas are nominal XOR perturbed, not forward-encryption residuals.",
        "Byte positions are zero-based in the serialized vectors.",
        "",
        "| Observation | Output XOR delta | Changed bytes | Equal positions |",
        "| --- | --- | ---: | --- |",
        *rows,
        "",
    ]
    if collisions:
        lines.append("FAIL: the stated premise that all 16 bytes differ in every observation.")
        for number, position, value in collisions:
            lines.append(
                f"Observation {number}, byte {position}: nominal = perturbed = `{value:02x}`."
            )
    else:
        lines.append("PASS: every observation has 16 differing output bytes.")
    lines.extend([
        "",
        "A zero output difference byte does not itself disprove an earlier-round fault:",
        "diffusion does not guarantee that every final difference byte is nonzero.",
        "If the all-bytes-differ premise is treated as a mandatory constraint, the",
        "supplied instance violates it independently of k. This does not establish",
        "inconsistency of the nine nominal encryption equations.",
        "",
        "## Remaining constraints and residuals",
        "",
        "For observations 1 through 9, the required residual is",
        "R_i(k) = AES-128_k(input_i) XOR nominal_i. Each must be 16 zero bytes.",
        "NOT CHECKED (all nine): no candidate k is available for substitution.",
        "No forward-encryption success or key uniqueness is claimed.",
        "",
        "NOT CHECKED: each perturbed output results from the stated internal corruption",
        "under the same k. The artifacts provide no precise corruption map, location,",
        "magnitude, or rule linking corruption across observations. Models A, B, and C",
        "are alternative hypotheses; none is selected and specified as an exact model.",
        "In particular, unspecified infection masks cannot supply testable equations.",
        "The two negative-model conclusions in TASK.md are assertions, not reproduced",
        "checks in this audit. They neither provide a candidate k nor specify the",
        "remaining perturbation model.",
        "",
        "NOT CHECKED: inverse images of the three target blocks; these require k.",
        "The target blocks have no supplied inverse values and add no known-pair constraints.",
        "",
        "## What remains necessary",
        "",
        "Correct the all-bytes-differ premise or the corresponding observation, and",
        "supply a precise perturbation model if perturbations are intended to support",
        "recovery. The nominal equations already define a finite candidate search, but",
        "this audit supplies neither an efficient recovery method nor a uniqueness proof.",
        "An exact perturbation model would permit further analysis; its availability",
        "alone would not guarantee tractable recovery.",
        "",
        "Run: `python3 reproduce.py`. Expected exit status: 2 (unresolved).",
        "",
    ])
    (directory / "verification.md").write_text("\n".join(lines), encoding="utf-8")
    print("PASS: vector counts, hexadecimal representation, lengths, and supplied-byte bounds")
    print(f"Output difference check: {len(collisions)} equal byte position(s)")
    for number, position, value in collisions:
        print(f"Observation {number}, byte {position}: nominal = perturbed = {value:02x}")
    print("UNRESOLVED: no recovered k; all nine AES residual checks remain unperformed")
    print("Wrote verification.md; no solution.json generated")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
