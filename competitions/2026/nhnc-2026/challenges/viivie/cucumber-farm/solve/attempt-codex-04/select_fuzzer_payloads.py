#!/usr/bin/env python3
"""Select a bounded high-signal subset from b64_decoder_pair_fuzzer output."""
from __future__ import annotations

import json
import re
import shutil
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FUZZ_ROOT = HERE / "b64-differential-output"
OUT_ROOT = HERE / "selected-b64-payloads"

PREFERRED_LABEL_HINTS = [
    "orig_sep",
    "orig_pad_sep",
    "orig_nopad_sep",
    "forged_sep_orig",
    "rce_sep_orig",
]
PREFERRED_SEPS = ["bang", "newline", "high80", "utf8_eacute", "dot"]
PREFERRED_LOADERS = ["last_b64_segment", "longest_b64_segment", "after_last_padding", "first_b64_segment"]


def latest_candidates_json() -> Path:
    paths = sorted(FUZZ_ROOT.glob("*/decoder_pair_candidates.json"))
    if not paths:
        raise SystemExit("no decoder_pair_candidates.json found; run b64_decoder_pair_fuzzer.py first")
    return paths[-1]


def score(c: dict) -> tuple[int, str]:
    label = c["label"]
    s = 0
    for idx, hint in enumerate(PREFERRED_LABEL_HINTS):
        if label.startswith(hint):
            s += 100 - idx * 5
            break
    for idx, sep in enumerate(PREFERRED_SEPS):
        if label.endswith("_" + sep) or ("_" + sep + "_") in label:
            s += 50 - idx * 3
            break
    if c["loader_target"] == "rce":
        s += 20
    if c["loader_decoder"] in PREFERRED_LOADERS:
        s += 10 - PREFERRED_LOADERS.index(c["loader_decoder"])
    if c["verifier_decoder"] in {"py_lenient_all", "before_first_padding", "first_b64_segment"}:
        s += 5
    return (-s, label)


def safe_name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text)[:180]


def main() -> int:
    src_json = latest_candidates_json()
    data = json.loads(src_json.read_text(encoding="utf-8"))
    candidates = data["candidates"]
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    payload_dir = out_dir / "payloads"
    payload_dir.mkdir(parents=True, exist_ok=True)

    selected = []
    seen_pair_target = set()
    for c in sorted(candidates, key=score):
        key = (c["verifier_decoder"], c["loader_decoder"], c["loader_target"])
        if key in seen_pair_target:
            continue
        seen_pair_target.add(key)
        src = HERE / c["body_file"]
        dst_name = safe_name(f"{len(selected):03d}_{c['loader_target']}_{c['verifier_decoder']}__{c['loader_decoder']}__{c['label']}.bak")
        dst = payload_dir / dst_name
        shutil.copyfile(src, dst)
        rec = dict(c)
        rec["selected_file"] = str(dst.relative_to(HERE))
        selected.append(rec)
        if len(selected) >= 96:
            break

    manifest = {
        "source": str(src_json.relative_to(HERE)),
        "selected_count": len(selected),
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# selected_b64_payloads",
        "",
        f"source: `{src_json.relative_to(HERE)}`",
        f"selected_count: {len(selected)}",
        f"payload_dir: `{payload_dir.relative_to(HERE)}`",
        "",
    ]
    for rec in selected:
        lines.append(
            f"- `{rec['loader_target']}` verifier=`{rec['verifier_decoder']}` "
            f"loader=`{rec['loader_decoder']}` label=`{rec['label']}` file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
