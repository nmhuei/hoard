#!/usr/bin/env python3
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT_JSON = ROOT / "96_artifact_flag_receipt_triage.json"
OUT_TEXT = ROOT / "96_artifact_flag_receipt_triage.out"

FLAG_RE = re.compile(rb"NHNC\{[^}\r\n]{1,200}\}")
RECEIPT_RE = re.compile(rb"(?i)(private[_ -]?receipt|archive/receipt|receipt|secret|flag)")
DUMMY_HINT_RE = re.compile(
    rb"(?i)(codex|local|dummy|sample|test|placeholder|fake|harness|receipt_dom_clobber|NHNC\{\.\.\.\})"
)
REMOTE_HINT_RE = re.compile(rb"(?i)(nhnc[0-9]*\.whale-tw\.com|whale-tw\.com|https://)")


def read_bytes(path: Path, cap: int = 8 * 1024 * 1024) -> bytes:
    try:
        data = path.read_bytes()
    except OSError as exc:
        return f"<read-error {exc}>".encode()
    if len(data) > cap:
        return data[:cap] + b"\n<TRUNCATED_BY_TRIAGE>\n"
    return data


def classify_flag(flag: bytes, path: Path, context: bytes) -> str:
    blob = flag + b"\n" + context
    if DUMMY_HINT_RE.search(blob):
        return "local_or_dummy"
    if REMOTE_HINT_RE.search(blob) or path.name.startswith(("17_", "19_", "28_", "32_", "39_", "40_", "43_", "85_", "88_")):
        return "remote_context"
    return "unknown_context"


def snippet(data: bytes, start: int, end: int, radius: int = 180) -> str:
    lo = max(0, start - radius)
    hi = min(len(data), end + radius)
    s = data[lo:hi]
    return s.decode("utf-8", "replace").replace("\n", "\\n")


def main() -> int:
    records = []
    receipt_hits = []
    file_count = 0
    scanned_bytes = 0

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if path.name in {OUT_JSON.name, OUT_TEXT.name}:
            continue
        if path.suffix in {".so", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".pyc"}:
            continue
        if "/work/handout_copy/" in str(path):
            continue
        file_count += 1
        data = read_bytes(path)
        scanned_bytes += len(data)

        for m in FLAG_RE.finditer(data):
            ctx = data[max(0, m.start() - 300) : min(len(data), m.end() + 300)]
            records.append(
                {
                    "path": str(path.relative_to(ROOT)),
                    "flag": m.group(0).decode("utf-8", "replace"),
                    "classification": classify_flag(m.group(0), path, ctx),
                    "snippet": snippet(data, m.start(), m.end()),
                }
            )

        for m in RECEIPT_RE.finditer(data):
            # Keep this small; these are steering/context hits, not flag candidates.
            if len(receipt_hits) >= 120:
                continue
            receipt_hits.append(
                {
                    "path": str(path.relative_to(ROOT)),
                    "term": m.group(0).decode("utf-8", "replace"),
                    "snippet": snippet(data, m.start(), m.end(), 100),
                }
            )

    by_class = {}
    for rec in records:
        by_class[rec["classification"]] = by_class.get(rec["classification"], 0) + 1

    result = {
        "approach": "artifact-corpus flag/receipt triage",
        "file_count": file_count,
        "scanned_bytes": scanned_bytes,
        "flag_hit_count": len(records),
        "flag_counts_by_classification": by_class,
        "candidate_flags": [r for r in records if r["classification"] != "local_or_dummy"],
        "all_flags": records,
        "receipt_hit_sample_count": len(receipt_hits),
        "receipt_hit_sample": receipt_hits,
    }

    OUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        f"file_count={file_count}",
        f"scanned_bytes={scanned_bytes}",
        f"flag_hit_count={len(records)}",
        f"flag_counts_by_classification={by_class}",
        f"candidate_flag_count={len(result['candidate_flags'])}",
        f"receipt_hit_sample_count={len(receipt_hits)}",
    ]
    for rec in result["candidate_flags"]:
        lines.append(f"candidate {rec['classification']} {rec['path']} {rec['flag']}")
    OUT_TEXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
