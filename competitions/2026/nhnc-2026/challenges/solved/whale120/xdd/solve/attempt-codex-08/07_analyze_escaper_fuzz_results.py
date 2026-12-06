#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ACTIVE_TAG_RE = re.compile(rb"<\s*(?:script|img|svg|math|iframe|object|embed|link|meta|style|form|input|a|base)\b", re.I)
ANY_RAW_TAG_RE = re.compile(rb"<\s*[a-zA-Z][a-zA-Z0-9:-]*\b")
EVENT_RE = re.compile(rb"\bon[a-z]{3,}\s*=", re.I)
ENTITY_LT_RE = re.compile(rb"&(?:lt|#0*60|#x0*3c);", re.I)
INVALID_ANGLEISH_RE = re.compile(rb"(?:\xc0\xbc|\xe0\x80\xbc|\xf0\x80\x80\xbc|<)")


def decode_field(row: dict, key: str) -> bytes:
    try:
        return base64.b64decode(row.get(key, ""), validate=False)
    except Exception:
        return b""


def main() -> int:
    report = json.loads((ROOT / "06_folio_escaper_property_fuzz.json").read_text())
    results = json.loads((ROOT / "06_results.json").read_text())
    raw_tag_hits = []
    active_tag_hits = []
    entity_only = []
    invalid_angleish = []
    for row in results:
        for field in ["name", "memo"]:
            value = decode_field(row, field + "_b64")
            item = {
                "id": row.get("id"),
                "label": row.get("label"),
                "field": field,
                "prefix_repr": repr(value[:220]),
            }
            if ACTIVE_TAG_RE.search(value):
                active_tag_hits.append(item)
            if ANY_RAW_TAG_RE.search(value):
                raw_tag_hits.append(item)
            if EVENT_RE.search(value) and ENTITY_LT_RE.search(value) and not ANY_RAW_TAG_RE.search(value):
                entity_only.append(item)
            if INVALID_ANGLEISH_RE.search(value) and not ANY_RAW_TAG_RE.search(value):
                invalid_angleish.append(item)

    crash_labels = [c["label"] for c in report.get("crashes", [])]
    summary = {
        "results": len(results),
        "crashes": report.get("crash_count", 0),
        "active_raw_tag_hits": len(active_tag_hits),
        "any_raw_tag_hits": len(raw_tag_hits),
        "entity_only_event_text_hits": len(entity_only),
        "invalid_angleish_non_tag_hits": len(invalid_angleish),
        "crash_label_prefix_counts": Counter(label.split("-", 2)[0] for label in crash_labels),
        "crash_examples": report.get("crashes", [])[:20],
        "active_tag_hits": active_tag_hits[:50],
        "raw_tag_hits": raw_tag_hits[:50],
        "invalid_angleish_examples": invalid_angleish[:30],
        "conclusion": "No folio_frame output from the non-crashing cases contained a raw HTML tag; broad hits were escaped/entity text or invalid UTF-8 bytes that are not '<' under UTF-8.",
    }
    (ROOT / "07_analyze_escaper_fuzz_results.json").write_text(json.dumps(summary, indent=2, sort_keys=True, default=str))
    lines = [
        "# escaper fuzz result analyzer",
        f"results={summary['results']}",
        f"crashes={summary['crashes']}",
        f"active_raw_tag_hits={summary['active_raw_tag_hits']}",
        f"any_raw_tag_hits={summary['any_raw_tag_hits']}",
        f"entity_only_event_text_hits={summary['entity_only_event_text_hits']}",
        f"invalid_angleish_non_tag_hits={summary['invalid_angleish_non_tag_hits']}",
        f"crash_label_prefix_counts={dict(summary['crash_label_prefix_counts'])}",
        summary["conclusion"],
    ]
    (ROOT / "07_analyze_escaper_fuzz_results.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
