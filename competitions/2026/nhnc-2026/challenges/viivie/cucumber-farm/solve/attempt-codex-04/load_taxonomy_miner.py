#!/usr/bin/env python3
"""Extract prior /api/load taxonomy evidence from local attempt artifacts."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLVE = HERE.parent
OUT = HERE / "load-taxonomy-miner-output"
LOAD_RE = re.compile(r"(/api/load|positive_sample|bad.?digest|invalid.?digest|invalid.?save|pickle|unpickl|body_preview|response|error)", re.I)
REDACT_REPLACEMENTS = [
    (re.compile(r'("actionToken"\s*:\s*")[^"]+', re.I), r'\1[REDACTED]'),
    (re.compile(r"(X-Action-Token[:=]\s*)[A-Za-z0-9_.:-]+", re.I), r"\1[REDACTED]"),
    (re.compile(r"(cc_session=)[A-Za-z0-9_.:-]+", re.I), r"\1[REDACTED]"),
]
SKIP_PARTS = {"__pycache__", "payloads", "rce-gadget-output"}


def redact(text: str) -> str:
    for rx, repl in REDACT_REPLACEMENTS:
        text = rx.sub(repl, text)
    return text


def files() -> list[Path]:
    out = []
    for attempt in sorted(SOLVE.glob("attempt-*")):
        if attempt == HERE:
            continue
        for path in attempt.rglob("*"):
            if not path.is_file():
                continue
            if any(part in SKIP_PARTS for part in path.parts):
                continue
            if path.suffix in {".bak", ".pickle", ".pyc", ".png", ".jpg", ".jpeg", ".gif", ".zip", ".ico"}:
                continue
            try:
                if path.stat().st_size > 4_000_000:
                    continue
            except OSError:
                continue
            out.append(path)
    return out


def json_extract(path: Path, text: str) -> list[dict]:
    rows = []
    if path.suffix not in {".json", ".jsonl"}:
        return rows
    raw_rows = text.splitlines() if path.suffix == ".jsonl" else [text]
    for raw in raw_rows[:2000]:
        try:
            obj = json.loads(raw)
        except Exception:
            continue
        rendered = json.dumps(obj, ensure_ascii=False, sort_keys=True)
        if LOAD_RE.search(rendered):
            rows.append({"kind": "json", "snippet": redact(rendered[:1200])})
    return rows[:80]


def line_extract(text: str) -> list[dict]:
    rows = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if LOAD_RE.search(line):
            clean = redact(line.strip())
            if len(clean) > 1200:
                clean = clean[:1200] + "..."
            rows.append({"kind": "line", "line": lineno, "snippet": clean})
    return rows[:80]


def main() -> int:
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for path in files():
        rel = str(path.relative_to(SOLVE))
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rows = json_extract(path, text) + line_extract(text)
        if rows:
            results.append({"file": rel, "matches": rows[:80]})

    summary = {"file_count": len(files()), "matched_file_count": len(results), "results": results}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# load_taxonomy_miner", "", f"file_count: {summary['file_count']}", f"matched_file_count: {len(results)}", ""]
    for item in results:
        lines.append(f"## {item['file']}")
        for row in item["matches"][:20]:
            loc = f":{row['line']}" if "line" in row else ""
            lines.append(f"- {row['kind']}{loc} {row['snippet']}")
        lines.append("")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if results else 1


if __name__ == "__main__":
    raise SystemExit(main())
