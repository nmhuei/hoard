#!/usr/bin/env python3
"""Harvest flags and nonce markers from saved live probe outputs."""
from __future__ import annotations

import argparse
import codecs
import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "harvest-output"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,240}\}")
MARKER_RE = re.compile(r"CDX04_[A-Z0-9_]{6,120}")
SCAN_DIRS = {
    "logic-oracle-output",
    "live-manifest-output",
    "live-rce-exfil-output",
    "full-battery-output",
    "autopilot-output",
}


def should_scan(path: Path) -> bool:
    if not path.is_file():
        return False
    if path.parts and "__pycache__" in path.parts:
        return False
    if path.suffix in {".py", ".bak", ".pickle", ".pyc"}:
        return False
    if path.name in {"prompt.txt", "continuation.txt", "session.log", "findings.md"}:
        return False
    if path.name.startswith("harvest.") or "harvest-output" in path.parts:
        return False
    return any(part in SCAN_DIRS for part in path.parts)


def preview(text: str, needle: str, radius: int = 220) -> str:
    idx = text.find(needle)
    if idx < 0:
        return ""
    start = max(0, idx - radius)
    end = min(len(text), idx + len(needle) + radius)
    return text[start:end].replace("\x00", "\\x00")


def collect_json_strings(obj) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for key, value in obj.items():
            out.extend(collect_json_strings(key))
            out.extend(collect_json_strings(value))
    elif isinstance(obj, list):
        for value in obj:
            out.extend(collect_json_strings(value))
    return out


def candidate_texts(data: bytes) -> list[str]:
    text = data.decode("utf-8", "replace")
    texts = [text]
    try:
        parsed = json.loads(text)
        strings = collect_json_strings(parsed)
        if strings:
            texts.append("\n".join(strings))
            for item in strings:
                if "\\u" in item or "\\n" in item or "\\x" in item:
                    try:
                        texts.append(codecs.decode(item, "unicode_escape"))
                    except Exception:
                        pass
    except Exception:
        pass
    if "\\u" in text or "\\n" in text or "\\x" in text:
        try:
            texts.append(codecs.decode(text, "unicode_escape"))
        except Exception:
            pass
    deduped = []
    seen = set()
    for item in texts:
        if item not in seen:
            seen.add(item)
            deduped.append(item)
    return deduped


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--marker", action="append", default=[])
    parser.add_argument("--root", default=str(HERE))
    args = parser.parse_args()

    root = Path(args.root)
    findings = []
    for path in sorted(root.rglob("*")):
        if not should_scan(path):
            continue
        try:
            data = path.read_bytes()
        except OSError:
            continue
        texts = candidate_texts(data)
        scan_text = "\n".join(texts)
        flags = sorted(flag for flag in set(FLAG_RE.findall(scan_text)) if flag != "NHNC{...}")
        markers = sorted(set(MARKER_RE.findall(scan_text) + [m for m in args.marker if m and m in scan_text]))
        if flags or markers:
            needles = flags + markers
            findings.append(
                {
                    "file": str(path.relative_to(HERE)),
                    "flags": flags,
                    "markers": markers,
                    "previews": {needle: preview(scan_text, needle) for needle in needles},
                }
            )

    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {"root": str(root), "marker_args": args.marker, "finding_count": len(findings), "findings": findings}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# live_result_harvester", "", f"finding_count: {len(findings)}", ""]
    for item in findings:
        lines.append(f"- `{item['file']}` flags={item['flags']} markers={item['markers']}")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if any(item["flags"] for item in findings) else 1


if __name__ == "__main__":
    raise SystemExit(main())
