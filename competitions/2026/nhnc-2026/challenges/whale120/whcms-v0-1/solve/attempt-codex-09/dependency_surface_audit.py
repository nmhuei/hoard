#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from collections import defaultdict


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "dependency_surface_audit"
EXTRACT = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all" / "whcms-web"

EDGE_PACKAGES = {
    "express",
    "serve-static",
    "send",
    "cookie-parser",
    "body-parser",
    "multer",
    "busboy",
    "sqlite3",
    "ws",
    "debug",
    "qs",
    "raw-body",
    "type-is",
    "parseurl",
    "path-to-regexp",
}

SINK_TERMS = [
    "child_process",
    "exec(",
    "execFile",
    "spawn",
    "eval(",
    "new Function",
    "Function(",
    "vm.",
    "readFile",
    "sendFile",
    "createReadStream",
    "pipe(",
    "proxy",
    "http.request",
    "net.connect",
]


def outfile(row: dict) -> Path:
    p = Path(row["outfile"])
    return p if p.is_absolute() else CHAL / p


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((EXTRACT / "manifest.json").read_text())["files"]
    by_path_type = {(r["path"], r["type"]): r for r in manifest}
    packages = []
    for (path, typ), row in sorted(by_path_type.items()):
        if typ != "1" or not path.endswith("/package.json") or "/node_modules/" not in path:
            continue
        try:
            pkg = json.loads(outfile(row).read_text(errors="replace"))
        except Exception as exc:
            packages.append({"path": path, "error": repr(exc)})
            continue
        name = pkg.get("name") or path.split("/node_modules/", 1)[1].split("/", 1)[0]
        packages.append({
            "name": name,
            "version": pkg.get("version"),
            "main": pkg.get("main"),
            "path": path,
            "interesting": name in EDGE_PACKAGES,
        })
    package_by_name = {p.get("name"): p for p in packages if p.get("name")}
    sink_hits = defaultdict(list)
    for row in manifest:
        path = row["path"]
        typ = row["type"]
        if typ not in {"0", "1"}:
            continue
        if not (path.startswith("/snapshot/chal/src") or "/node_modules/" in path):
            continue
        # Only plaintext JSON/type1 files can be searched meaningfully here; type0 is cached bytecode.
        if typ != "1":
            continue
        text = outfile(row).read_text(errors="replace")
        low = text.lower()
        for term in SINK_TERMS:
            if term.lower() in low:
                sink_hits[term].append(path)
    report = {
        "package_count": len(packages),
        "packages": packages,
        "edge_packages": {name: package_by_name.get(name) for name in sorted(EDGE_PACKAGES) if name in package_by_name},
        "sink_hits_in_plaintext_type1": {k: sorted(set(v)) for k, v in sink_hits.items()},
    }
    summary = {
        "package_count": len(packages),
        "edge_packages": report["edge_packages"],
        "missing_edge_packages": sorted(name for name in EDGE_PACKAGES if name not in package_by_name),
        "sink_hits_in_plaintext_type1": report["sink_hits_in_plaintext_type1"],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
