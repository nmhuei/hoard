"""Validate the supplied observations without recovering secret material."""

import json
from pathlib import Path


def analyze(problem):
    rows = []
    for index, sample in enumerate(problem["samples"], 1):
        blocks = {name: bytes.fromhex(sample[name])
                  for name in ("pt", "ct_nominal", "ct_fault")}
        if any(len(value) != 16 for value in blocks.values()):
            raise ValueError(f"Sample {index}: expected 16-byte blocks")
        delta = bytes(a ^ b for a, b in
                      zip(blocks["ct_nominal"], blocks["ct_fault"]))
        rows.append({
            "sample": index,
            "xor_difference": delta.hex(),
            "differing_bytes": sum(value != 0 for value in delta),
            "bit_hamming_weight": sum(value.bit_count() for value in delta),
        })
    flag_ct = bytes.fromhex(problem["flag_ct"])
    return {
        "samples": rows,
        "same_output_xor_mask_across_samples":
            len({row["xor_difference"] for row in rows}) == 1,
        "flag_ciphertext_bytes": len(flag_ct),
        "flag_ciphertext_block_aligned": len(flag_ct) % 16 == 0,
        "limitations": [
            "One faulty observation per plaintext does not establish determinism.",
            "Ciphertext length alone does not identify ECB or CBC, or a CBC IV.",
            "These checks do not identify the fault mechanism or recover a key.",
        ],
    }


if __name__ == "__main__":
    directory = Path(__file__).resolve().parent
    report = analyze(json.loads((directory / "problem.json").read_text()))
    result = json.dumps(report, indent=2) + "\n"
    (directory / "observation_report.json").write_text(result)
    print(result, end="")
