#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "dependency_middleware_audit"
VFS = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all" / "whcms-web"

PACKAGES = [
    "express",
    "send",
    "serve-static",
    "body-parser",
    "multer",
    "busboy",
    "cookie-parser",
    "cookie",
    "sqlite3",
    "path-to-regexp",
    "qs",
    "raw-body",
    "finalhandler",
    "proxy-addr",
    "parseurl",
    "range-parser",
]


def decode_package_json(path: Path) -> dict | None:
    try:
        text = path.read_text(errors="replace")
        start = text.find("{")
        end = text.rfind("}")
        if start == -1 or end == -1:
            return None
        return json.loads(text[start : end + 1])
    except Exception:
        return None


def package_files() -> dict[str, list[Path]]:
    found: dict[str, list[Path]] = {name: [] for name in PACKAGES}
    for p in VFS.rglob("*package.json*.brdec"):
        s = p.name
        for name in PACKAGES:
            encoded = "__node_modules__" + name.replace("/", "__") + "__package.json"
            scoped_encoded = "__node_modules__" + name.replace("@", "@").replace("/", "__") + "__package.json"
            if encoded in s or scoped_encoded in s:
                found[name].append(p)
    return found


def scan_source_terms() -> dict[str, list[dict]]:
    terms = [
        "express.static",
        "bodyParser",
        "cookieParser",
        "multer",
        "upload.single",
        "server.on",
        "upgrade",
        "createServer",
        "sendFile",
        "res.sendFile",
        "redirect",
        "requireLogin",
        "resolveInsideApp",
        "app.use",
        "app.get",
        "app.post",
    ]
    hits: dict[str, list[dict]] = {term: [] for term in terms}
    for p in VFS.rglob("*.brdec"):
        if p.stat().st_size > 2_000_000:
            continue
        text = p.read_text(errors="replace")
        for term in terms:
            idx = text.find(term)
            if idx != -1:
                hits[term].append(
                    {
                        "path": str(p.relative_to(CHAL)),
                        "offset": idx,
                        "context": text[max(0, idx - 180) : idx + 420],
                    }
                )
    return {k: v[:12] for k, v in hits.items() if v}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    files = package_files()
    packages = {}
    for name, paths in files.items():
        rows = []
        for p in sorted(paths):
            data = decode_package_json(p)
            rows.append(
                {
                    "path": str(p.relative_to(CHAL)),
                    "version": data.get("version") if data else None,
                    "main": data.get("main") if data else None,
                    "dependencies": data.get("dependencies", {}) if data else {},
                }
            )
        if rows:
            packages[name] = rows
    source_hits = scan_source_terms()
    report = {
        "approach": "Packaged dependency/middleware audit from extracted whcms-web VFS: identify unauth middleware surfaces and exact versions without route fuzzing.",
        "vfs": str(VFS.relative_to(CHAL)),
        "packages": packages,
        "source_hits": source_hits,
    }
    version_summary = {name: sorted({row["version"] for row in rows if row["version"]}) for name, rows in packages.items()}
    source_summary = {term: len(rows) for term, rows in source_hits.items()}
    notable = []
    for term, rows in source_hits.items():
        for row in rows:
            ctx = row["context"]
            if re.search(r"requireLogin|/upload|/dashboard|/public-key|/assets|upgrade|sendFile|static", ctx):
                notable.append({"term": term, "path": row["path"], "context": ctx[:500]})
    summary = {
        "version_summary": version_summary,
        "source_summary": source_summary,
        "notable_count": len(notable),
        "notable": notable[:30],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
