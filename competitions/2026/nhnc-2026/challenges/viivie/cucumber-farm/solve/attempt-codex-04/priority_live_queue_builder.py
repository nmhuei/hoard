#!/usr/bin/env python3
"""Build a small prioritized RCE probe queue from all generated manifests."""
from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "priority-live-queue-payloads"


def latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def load_manifest(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for rec in data.get("selected", []):
        rec = dict(rec)
        rec["source_manifest"] = str(path.relative_to(HERE))
        rows.append(rec)
    return rows


def score(rec: dict) -> int:
    text = " ".join(str(rec.get(k, "")) for k in ("label", "loader_target", "rce_variant", "verifier_decoder", "loader_decoder"))
    s = 0
    if "rce" in text.lower():
        s += 100
    if "write_webroot" in text:
        s += 40
    if "multi_write" in text:
        s += 45
    if "noeval_" in text:
        s += 60
    if "manual_noeval" in text:
        s += 95
    if "subprocess_getoutput" in text or "subprocess_check_output" in text:
        s += 45
    if "os_system" in text:
        s += 35
    if "raise_output" in text:
        s += 55
    if "raise_multi_write" in text:
        s += 80
    if "p0_" in text:
        s += 12
    if "flagonly_" in text:
        s += 28
    if "direct_" in text:
        s += 16
    if "canonical_numeric" in text:
        s += 18
    if "top_level_eval_dict" in text:
        s += 25
    if "top_level_eval_write_tmp" in text:
        s += 15
    if "py_lenient_all" in text:
        s += 25
    if "first_b64_segment" in text or "last_b64_segment" in text:
        s += 15
    if "outer_hex" in text and re.search(r"_(lf|crlf|space|tab)$", str(rec.get("label", ""))):
        s += 22
    if any(word in text for word in ("utf8_bom", "nul_interleave", "percent", "form_percent")):
        s += 20
    if "inner_unicode_boundary" in text:
        s += 24
    if rec.get("verifier_decoder") == "digest_logic":
        dl = rec.get("digest_len")
        if dl in {0, 1, 2, 63, 65}:
            s += 30
        elif dl in {4, 8, 16, 32}:
            s += 12
    body_len = int(rec.get("body_len", 999999))
    if body_len < 5000:
        s += 5
    return s


def main() -> int:
    manifest_patterns = [
        "selected-rce-variant-payloads/*/manifest.json",
        "inner-unicode-boundary-payloads/*/manifest.json",
        "outer-hex-differential-payloads/*/manifest.json",
        "text-outer-normalization-payloads/*/manifest.json",
        "digest-truncation-payloads/*/manifest.json",
    ]
    rows = []
    sources = []
    for pattern in manifest_patterns:
        path = latest(pattern)
        if path:
            sources.append(str(path.relative_to(HERE)))
            rows.extend(load_manifest(path))

    selected = []
    seen = set()
    for rec in sorted(rows, key=lambda item: (-score(item), item.get("body_len", 0), item.get("label", ""))):
        if "rce" not in str(rec.get("loader_target", "")).lower() and "rce" not in str(rec.get("rce_variant", "")).lower():
            continue
        payload_path = HERE / rec["selected_file"]
        if not payload_path.exists():
            continue
        digest = rec.get("body_sha256") or hashlib.sha256(payload_path.read_bytes()).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        rec = dict(rec)
        rec["priority_score"] = score(rec)
        selected.append(rec)
        if len(selected) >= 96:
            break

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "sources": sources,
        "selected_count": len(selected),
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# priority_live_queue", "", f"selected_count: {len(selected)}", "", "sources:"]
    lines.extend(f"- `{source}`" for source in sources)
    lines.append("")
    for rec in selected[:96]:
        lines.append(
            f"- score={rec['priority_score']} target=`{rec.get('loader_target')}` "
            f"variant=`{rec.get('rce_variant', '')}` file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
