#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import stat
import zipfile


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "public_asset_inventory_audit"
HANDOUT_ZIP = CHAL / "handout" / "dist.zip"
VFS_ROOT = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract"
MODULE_DUMP = CHAL / "solve" / "attempt-codex-03" / "module_dump"


KEYWORDS = [
    "asset",
    "public",
    "static",
    "view",
    "template",
    "html",
    "css",
    "js",
    "flag",
    "readflag",
    "debug",
    "admin",
    "upload",
]


def zip_inventory() -> list[dict]:
    rows = []
    with zipfile.ZipFile(HANDOUT_ZIP) as zf:
        for info in zf.infolist():
            mode = (info.external_attr >> 16) & 0xFFFF
            is_link = stat.S_ISLNK(mode)
            name = info.filename
            hit = any(k in name.lower() for k in KEYWORDS)
            row = {
                "name": name,
                "size": info.file_size,
                "mode": oct(mode),
                "is_dir": info.is_dir(),
                "is_symlink": is_link,
                "keyword_hit": hit,
            }
            if hit or is_link:
                rows.append(row)
    return rows


def vfs_inventory() -> dict:
    manifests = {}
    for manifest in sorted(VFS_ROOT.glob("*/manifest.json")):
        data = json.loads(manifest.read_text(encoding="utf-8"))
        entries = data.get("files", data) if isinstance(data, dict) else data
        paths = []
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            path = entry.get("path", "")
            if any(k in path.lower() for k in KEYWORDS):
                paths.append(entry)
        manifests[manifest.parent.name] = paths
    return manifests


def module_dump_inventory() -> dict:
    rows = {}
    for fp in sorted(MODULE_DUMP.glob("**/*")):
        if not fp.is_file():
            continue
        rel = str(fp.relative_to(MODULE_DUMP))
        if any(k in rel.lower() for k in KEYWORDS):
            rows[rel] = {"size": fp.stat().st_size}
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    result = {
        "handout_zip": str(HANDOUT_ZIP.relative_to(CHAL)),
        "zip_keyword_or_symlink_entries": zip_inventory(),
        "vfs_keyword_entries": vfs_inventory(),
        "module_dump_keyword_files": module_dump_inventory(),
    }
    summary = {
        "zip_hit_count": len(result["zip_keyword_or_symlink_entries"]),
        "zip_symlink_count": sum(1 for r in result["zip_keyword_or_symlink_entries"] if r["is_symlink"]),
        "vfs_hit_counts": {k: len(v) for k, v in result["vfs_keyword_entries"].items()},
        "module_dump_hit_count": len(result["module_dump_keyword_files"]),
        "public_or_static_vfs_paths": {
            k: [e.get("path") for e in v if any(x in e.get("path", "").lower() for x in ["public", "static", "asset", "view", "html"])]
            for k, v in result["vfs_keyword_entries"].items()
        },
        "flag_or_debug_zip_entries": [
            r for r in result["zip_keyword_or_symlink_entries"] if any(x in r["name"].lower() for x in ["flag", "readflag", "debug"])
        ],
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
