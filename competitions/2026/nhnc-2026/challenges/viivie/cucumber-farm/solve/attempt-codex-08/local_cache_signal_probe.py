#!/usr/bin/env python3
import json
import os
import re
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CHAL_ROOT = ROOT.parents[1]
COMP_ROOT = CHAL_ROOT.parents[2]
OUT = ROOT / "local-cache-signal-probe"
PATTERNS = [
    re.compile(r"cucumber[- ]?farm", re.I),
    re.compile(r"\bviivie\b", re.I),
    re.compile(r"chal3\.teagod\.tech", re.I),
    re.compile(r"attempt-codex-08", re.I),
    re.compile(r"connection_info|solution|hint|create|Internal server error", re.I),
    re.compile(r"NHNC\{[^}\n\r]{1,200}\}"),
]
TEXT_EXTS = {".md", ".txt", ".json", ".jsonl", ".yml", ".yaml", ".log", ".out", ".html", ".body"}
SKIP_PARTS = {
    "inner-unicode-boundary-payloads",
    "payloads",
    "__pycache__",
    ".git",
    "solved",
}


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def redact_flags(s):
    return re.sub(r"NHNC\{[^}\n\r]{1,200}\}", "<redacted-flag-like>", s)


def include_file(path):
    if path.name == ".token":
        return False
    parts = set(path.parts)
    if parts & SKIP_PARTS:
        return False
    if path.suffix.lower() not in TEXT_EXTS:
        return False
    try:
        size = path.stat().st_size
    except OSError:
        return False
    return size <= 1_000_000


def candidate_files():
    bases = [
        COMP_ROOT / "README.md",
        COMP_ROOT / "STATUS.md",
        COMP_ROOT / ".sweep" / "notify.log",
        COMP_ROOT / ".sweep" / "state.json",
        COMP_ROOT / ".sweep" / "start.out",
        CHAL_ROOT / "README.md",
        CHAL_ROOT / "meta.yml",
        CHAL_ROOT / "solve" / "INBOX.md",
    ]
    for p in bases:
        if p.exists() and include_file(p):
            yield p
    for dirpath, dirnames, filenames in os.walk(CHAL_ROOT / "solve"):
        dirnames[:] = [d for d in dirnames if d not in SKIP_PARTS]
        for fn in filenames:
            p = Path(dirpath) / fn
            if include_file(p):
                yield p


def scan_file(path):
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        return {"path": str(path), "error": repr(e), "matches": []}
    lines = text.splitlines()
    matches = []
    for i, line in enumerate(lines, 1):
        if any(p.search(line) for p in PATTERNS):
            matches.append({
                "line": i,
                "text": redact_flags(line[:500]),
            })
            if len(matches) >= 12:
                break
    stat = path.stat()
    return {
        "path": str(path.relative_to(COMP_ROOT)),
        "size": stat.st_size,
        "mtime": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(stat.st_mtime)),
        "matches": matches,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scanned = []
    interesting = []
    for p in sorted(set(candidate_files())):
        item = scan_file(p)
        scanned.append(item["path"])
        if item.get("matches"):
            interesting.append(item)
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "comp_root": str(COMP_ROOT),
        "challenge_root": str(CHAL_ROOT),
        "scanned_count": len(scanned),
        "scanned": scanned,
        "interesting": interesting,
    }
    out = OUT / f"summary-{now_tag()}.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "summary": str(out.relative_to(ROOT)),
        "scanned_count": len(scanned),
        "interesting": interesting[:20],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
