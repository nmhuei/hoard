#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CSS = ROOT / "work/handout_copy/dist/app/public/assets/app.css"


PATTERNS = {
    "imports": r"@import\b",
    "urls": r"url\s*\(",
    "image_set": r"image-set\s*\(",
    "attr": r"attr\s*\(",
    "font_face": r"@font-face\b",
    "moz_binding": r"-moz-binding\b|behavior\s*:",
    "generated_content": r"content\s*:",
    "cursor": r"cursor\s*:",
    "list_style": r"list-style",
    "counter": r"counter\s*\(",
}


def main() -> int:
    css = CSS.read_text()
    hits = {}
    for name, pattern in PATTERNS.items():
        rows = []
        for match in re.finditer(pattern, css, re.I):
            line_no = css.count("\n", 0, match.start()) + 1
            line = css.splitlines()[line_no - 1].strip()
            rows.append({"line": line_no, "text": line})
        hits[name] = rows
    report = {
        "css_path": str(CSS),
        "length": len(css),
        "hits": hits,
        "has_fetching_css_gadget": any(hits[k] for k in ["imports", "urls", "image_set", "font_face", "moz_binding"]),
        "has_generated_content_gadget": bool(hits["generated_content"] or hits["attr"] or hits["counter"]),
    }
    (ROOT / "22_trusted_css_gadget_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# trusted css gadget audit",
        f"length={report['length']}",
        f"has_fetching_css_gadget={report['has_fetching_css_gadget']}",
        f"has_generated_content_gadget={report['has_generated_content_gadget']}",
    ]
    for name, rows in hits.items():
        if rows:
            lines.append(f"{name}=" + json.dumps(rows, sort_keys=True))
    (ROOT / "22_trusted_css_gadget_audit.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
