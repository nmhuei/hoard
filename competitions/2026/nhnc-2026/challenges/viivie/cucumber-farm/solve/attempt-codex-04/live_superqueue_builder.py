#!/usr/bin/env python3
"""Build a deduplicated high-priority RCE superqueue across all live manifests."""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "live-superqueue-payloads"


def latest(pattern: str) -> Path | None:
    paths = sorted(HERE.glob(pattern))
    return paths[-1] if paths else None


def load_rows(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for rec in data.get("selected", []):
        rec = dict(rec)
        rec["source_manifest"] = str(path.relative_to(HERE))
        rows.append(rec)
    return rows


def is_rce(rec: dict) -> bool:
    text = " ".join(str(rec.get(k, "")) for k in ("loader_target", "rce_variant", "label"))
    return "rce" in text.lower()


def score(rec: dict) -> int:
    text = " ".join(
        str(rec.get(k, ""))
        for k in ("label", "loader_target", "rce_variant", "verifier_decoder", "loader_decoder", "source_manifest")
    )
    s = int(rec.get("priority_score", 0))
    s += int(rec.get("coverage_pair_count", 0)) * 2
    s += len(rec.get("coverage_new_pairs_at_select", [])) * 8
    if "flagonly_" in text:
        s += 82
    if "direct_" in text:
        s += 70
    if "noeval_" in text:
        s += 75
    if "manual_noeval" in text:
        s += 110
    if "subprocess_getoutput" in text or "subprocess_check_output" in text:
        s += 55
    if "os_system" in text:
        s += 42
    if "raise_multi_write" in text:
        s += 90
    elif "raise_output" in text:
        s += 65
    if "multi_write" in text:
        s += 45
    if "p0_" in text:
        s += 30
    if "inner_unicode_boundary" in text:
        s += 35
    if "outer_hex" in text:
        s += 30
    if "text_outer_normalization" in text:
        s += 25
    if "digest_logic" in text or "digest-truncation" in text:
        s += 28
        digest_len = rec.get("digest_len")
        if digest_len in {0, 1, 2, 63, 65}:
            s += 30
    if "py_lenient_all" in text:
        s += 20
    if "last_b64_segment" in text or "first_b64_segment" in text:
        s += 15
    body_len = int(rec.get("body_len", 999999))
    if body_len < 2500:
        s += 25
    elif body_len < 5000:
        s += 12
    return s


def main() -> int:
    patterns = [
        "coverage-guided-queue-payloads/*/manifest.json",
        "priority-live-queue-payloads/*/manifest.json",
        "selected-rce-variant-payloads/*/manifest.json",
        "inner-unicode-boundary-payloads/*/manifest.json",
        "outer-hex-differential-payloads/*/manifest.json",
        "text-outer-normalization-payloads/*/manifest.json",
        "digest-truncation-payloads/*/manifest.json",
    ]
    sources = []
    rows = []
    for pattern in patterns:
        path = latest(pattern)
        if not path:
            continue
        sources.append(str(path.relative_to(HERE)))
        rows.extend(load_rows(path))

    by_hash = {}
    for rec in rows:
        if not is_rce(rec):
            continue
        payload_path = HERE / rec["selected_file"]
        if not payload_path.exists():
            continue
        digest = rec.get("body_sha256") or hashlib.sha256(payload_path.read_bytes()).hexdigest()
        rec = dict(rec)
        rec["body_sha256"] = digest
        rec["superqueue_score"] = score(rec)
        old = by_hash.get(digest)
        if old is None or rec["superqueue_score"] > old["superqueue_score"]:
            by_hash[digest] = rec

    selected = sorted(by_hash.values(), key=lambda rec: (-rec["superqueue_score"], int(rec.get("body_len", 999999)), rec["selected_file"]))[:512]

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "sources": sources,
        "candidate_count": len(by_hash),
        "selected_count": len(selected),
        "selected": selected,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# live_superqueue",
        "",
        f"candidate_count: {len(by_hash)}",
        f"selected_count: {len(selected)}",
        "",
        "sources:",
    ]
    lines.extend(f"- `{source}`" for source in sources)
    lines.append("")
    for rec in selected[:120]:
        lines.append(
            f"- score={rec['superqueue_score']} target=`{rec.get('loader_target')}` "
            f"variant=`{rec.get('rce_variant', '')}` file=`{rec['selected_file']}`"
        )
    (out_dir / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if selected else 1


if __name__ == "__main__":
    raise SystemExit(main())
