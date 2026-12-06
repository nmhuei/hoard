#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "handout_textual_content_audit"
ZIP = CHAL / "handout" / "dist.zip"

KEYWORDS = [
    "NHNC{",
    "flag",
    "readflag",
    "/flag",
    "debug",
    "secret",
    "token",
    "sign-token",
    "admin",
    "whale",
    "process",
    "ffmpeg",
    "sourceMappingURL",
    "TODO",
    "FIXME",
    "eval",
    "Function(",
    "child_process",
    "exec",
    "spawn",
    "ws://",
    "/ws",
]
STRING_RE = re.compile(rb"[\x20-\x7e]{4,}")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def strings(data: bytes) -> list[str]:
    return [m.group(0).decode("utf-8", "replace") for m in STRING_RE.finditer(data)]


def scan_entry(name: str, data: bytes) -> dict:
    textish = (
        name.endswith((".js", ".css", ".html", ".c", ".sh", "Dockerfile", ".json", ".txt", ".md"))
        or data[:200].count(b"\x00") == 0 and len(data) < 1024 * 1024
    )
    haystack = data.decode("utf-8", "replace") if textish else "\n".join(strings(data))
    hits = []
    for kw in KEYWORDS:
        idx = haystack.lower().find(kw.lower())
        if idx >= 0:
            hits.append(
                {
                    "keyword": kw,
                    "offset": idx,
                    "context": haystack[max(0, idx - 120): idx + 220],
                }
            )
    endpoint_hits = sorted(set(re.findall(r"/[A-Za-z0-9_./?=&%:-]{1,80}", haystack))) if textish else []
    interesting_endpoints = [
        e
        for e in endpoint_hits
        if any(x in e.lower() for x in ["ws", "login", "upload", "dashboard", "post", "assets", "public-key", "sign", "flag", "read", "debug"])
    ][:80]
    return {
        "sha256": sha256(data),
        "textish": textish,
        "keyword_hits": hits,
        "interesting_endpoints": interesting_endpoints,
        "string_count": len(strings(data)) if not textish else None,
    }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    entries = []
    hit_entries = []
    with zipfile.ZipFile(ZIP) as zf:
        for info in zf.infolist():
            mode = (info.external_attr >> 16) & 0xFFFF
            row = {
                "name": info.filename,
                "size": info.file_size,
                "mode": oct(mode),
                "is_dir": info.is_dir(),
                "is_symlink": stat.S_ISLNK(mode),
            }
            if not info.is_dir():
                data = zf.read(info)
                row.update(scan_entry(info.filename, data))
            entries.append(row)
            if row.get("keyword_hits") or row.get("interesting_endpoints") or row.get("is_symlink"):
                hit_entries.append(row)
    report = {"zip": str(ZIP.relative_to(CHAL)), "entries": entries, "hit_entries": hit_entries}
    summary = {
        "entry_count": len(entries),
        "symlink_count": sum(1 for e in entries if e["is_symlink"]),
        "public_or_view_entries": [e["name"] for e in entries if any(x in e["name"] for x in ["/public/", "/views/"])],
        "hit_entry_names": [e["name"] for e in hit_entries],
        "flag_read_debug_hits": [
            {
                "name": e["name"],
                "hits": [h for h in e.get("keyword_hits", []) if h["keyword"].lower() in {"nhnc{", "flag", "readflag", "/flag", "debug"}],
            }
            for e in hit_entries
            if any(h["keyword"].lower() in {"nhnc{", "flag", "readflag", "/flag", "debug"} for h in e.get("keyword_hits", []))
        ],
        "endpoint_map": {
            e["name"]: e.get("interesting_endpoints", [])
            for e in hit_entries
            if e.get("interesting_endpoints") and e.get("textish")
        },
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
