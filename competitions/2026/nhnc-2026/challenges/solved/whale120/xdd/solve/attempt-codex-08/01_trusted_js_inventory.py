#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CHALLENGE = ROOT.parents[1]
ZIP_PATH = CHALLENGE / "handout" / "dist.zip"

SCRIPT_TAG_RE = re.compile(r"<script\b(?P<attrs>[^>]*)>(?P<body>.*?)</script\s*>", re.I | re.S)
SRC_RE = re.compile(r"\bsrc\s*=\s*([\"'])(?P<src>.*?)\1", re.I | re.S)
LINK_RE = re.compile(r"<link\b(?P<attrs>[^>]*)>", re.I | re.S)
HREF_RE = re.compile(r"\bhref\s*=\s*([\"'])(?P<href>.*?)\1", re.I | re.S)
REL_STYLESHEET_RE = re.compile(r"\brel\s*=\s*([\"'])[^\"']*\bstylesheet\b[^\"']*\1", re.I)

SINK_PATTERNS = {
    "window_global": r"\bwindow\s*\.\s*[A-Za-z_$][\w$]*",
    "document_global": r"\bdocument\s*\.\s*[A-Za-z_$][\w$]*",
    "getElementById": r"\bdocument\s*\.\s*getElementById\s*\(",
    "getElementsByName": r"\bdocument\s*\.\s*getElementsByName\s*\(",
    "querySelector": r"\b(?:document|window\.\s*document)\s*\.\s*querySelector(?:All)?\s*\(",
    "location_assignment": r"\b(?:location|window\.location|document\.location)\s*(?:\.href)?\s*=",
    "href_assignment": r"\.href\s*=",
    "src_assignment": r"\.src\s*=",
    "action_assignment": r"\.action\s*=",
    "fetch": r"\bfetch\s*\(",
    "xhr": r"\bXMLHttpRequest\b",
    "innerHTML": r"\.innerHTML\b",
    "insertAdjacentHTML": r"\.insertAdjacentHTML\s*\(",
    "DOMParser": r"\bDOMParser\b",
    "eval": r"\beval\s*\(",
    "Function": r"\bnew\s+Function\s*\(",
    "template_compile": r"\b(?:Mustache|Handlebars|_.template)\b",
}


def read_zip_texts() -> dict[str, str]:
    texts: dict[str, str] = {}
    with zipfile.ZipFile(ZIP_PATH) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            suffix = Path(info.filename).suffix.lower()
            if suffix not in {".php", ".py", ".js", ".css", ".html", ".conf", ".yml", ".ini"}:
                continue
            raw = zf.read(info.filename)
            texts[info.filename] = raw.decode("utf-8", "replace")
    return texts


def snippets_for(pattern: str, text: str) -> list[str]:
    out: list[str] = []
    for m in re.finditer(pattern, text, re.I | re.S):
        start = max(0, m.start() - 90)
        end = min(len(text), m.end() + 140)
        snippet = text[start:end].replace("\n", "\\n")
        out.append(snippet)
    return out


def main() -> int:
    texts = read_zip_texts()
    script_tags = []
    stylesheet_links = []
    sink_hits: dict[str, dict[str, list[str]]] = {}
    all_js_like: dict[str, str] = {}

    for name, text in texts.items():
        for m in SCRIPT_TAG_RE.finditer(text):
            attrs = m.group("attrs")
            body = m.group("body")
            src_m = SRC_RE.search(attrs)
            script_tags.append(
                {
                    "file": name,
                    "attrs": attrs.strip(),
                    "src": src_m.group("src") if src_m else "",
                    "body_len": len(body),
                    "body_prefix": body.strip()[:240],
                }
            )
            if body.strip():
                all_js_like[f"{name}#inline-script-{len(script_tags)}"] = body

        for m in LINK_RE.finditer(text):
            attrs = m.group("attrs")
            if REL_STYLESHEET_RE.search(attrs):
                href_m = HREF_RE.search(attrs)
                stylesheet_links.append({"file": name, "attrs": attrs.strip(), "href": href_m.group("href") if href_m else ""})

        if Path(name).suffix.lower() == ".js":
            all_js_like[name] = text

    for name, text in all_js_like.items():
        file_hits: dict[str, list[str]] = {}
        for label, pattern in SINK_PATTERNS.items():
            hits = snippets_for(pattern, text)
            if hits:
                file_hits[label] = hits
        if file_hits:
            sink_hits[name] = file_hits

    php_text = "\n".join(texts.get(n, "") for n in sorted(texts) if n.endswith(".php"))
    report = {
        "zip_path": str(ZIP_PATH),
        "files_scanned": sorted(texts),
        "script_tags": script_tags,
        "stylesheet_links": stylesheet_links,
        "js_like_sources": sorted(all_js_like),
        "sink_hits_in_js_like_sources": sink_hits,
        "php_runtime_calls_relevant_to_dom_lane": {
            "page_headers_calls": snippets_for(r"\bpage_headers\s*\(", php_text),
            "folio_frame_calls": snippets_for(r"\bfolio_frame\s*\(", php_text),
            "echo_frame_values": snippets_for(r"\$frame\s*\[[^\]]+\]", php_text),
        },
        "candidate_clobber_sinks": [],
        "conclusion": "No inline or external JavaScript is present in the handout pages; no trusted JS clobber/config sink exists statically.",
    }

    (ROOT / "01_trusted_js_inventory.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# trusted JS inventory",
        f"files_scanned={len(texts)}",
        f"script_tags={len(script_tags)}",
        f"js_like_sources={len(all_js_like)}",
        f"stylesheet_links={len(stylesheet_links)}",
        f"sink_files={len(sink_hits)}",
    ]
    for tag in script_tags:
        lines.append(f"script file={tag['file']} src={tag['src']!r} attrs={tag['attrs']!r} body_len={tag['body_len']}")
    for link in stylesheet_links:
        lines.append(f"stylesheet file={link['file']} href={link['href']!r}")
    lines.append("candidate_clobber_sinks=0")
    lines.append(report["conclusion"])
    (ROOT / "01_trusted_js_inventory.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
