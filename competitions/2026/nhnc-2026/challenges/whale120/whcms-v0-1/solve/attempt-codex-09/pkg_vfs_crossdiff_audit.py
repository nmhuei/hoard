#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from collections import defaultdict


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "pkg_vfs_crossdiff_audit"
ROOT = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract"
BUNDLES = ["whcms-init", "whcms-web", "whcms-signer"]

APP_PATH_PREFIX = "/snapshot/chal/src"
INTERESTING_TERMS = [
    "flag",
    "readflag",
    "/flag",
    "debug",
    "sign-token",
    "whws",
    "child_process",
    "exec",
    "spawn",
    "system",
    "upload",
    "public-key",
    "login",
]


def sha_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_manifest(bundle: str) -> list[dict]:
    with (ROOT / bundle / "manifest.json").open() as f:
        return json.load(f)["files"]


def outfile(bundle: str, row: dict) -> Path:
    p = Path(row["outfile"])
    if p.is_absolute():
        return p
    return CHAL / p


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows_by_bundle = {b: load_manifest(b) for b in BUNDLES}
    app_rows = {}
    for b, rows in rows_by_bundle.items():
        app_rows[b] = [
            {
                "path": r["path"],
                "type": r["type"],
                "decoded_size": r.get("decoded_size"),
                "sha256": sha_file(outfile(b, r)),
                "outfile": str(outfile(b, r).relative_to(CHAL)),
            }
            for r in rows
            if r["path"].startswith(APP_PATH_PREFIX)
        ]
    by_key: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
    for b, rows in app_rows.items():
        for r in rows:
            by_key[(r["path"], r["type"])][b] = r
    diff_rows = []
    for (path, typ), per in sorted(by_key.items()):
        shas = {b: per.get(b, {}).get("sha256") for b in BUNDLES}
        diff_rows.append({
            "path": path,
            "type": typ,
            "present": [b for b in BUNDLES if b in per],
            "all_same": len(set(v for v in shas.values() if v)) <= 1 and all(shas.values()),
            "sha256": shas,
            "sizes": {b: per.get(b, {}).get("decoded_size") for b in BUNDLES},
        })
    term_hits = {}
    for b, rows in app_rows.items():
        hits = []
        for r in rows:
            if r["type"] != "3":
                continue
            text = outfile(b, {"outfile": r["outfile"]}).read_text(errors="replace")
            low = text.lower()
            found = [t for t in INTERESTING_TERMS if t in low]
            if found:
                hits.append({"path": r["path"], "type": r["type"], "terms": found, "text": text[:500]})
        term_hits[b] = hits
    report = {
        "root": str(ROOT),
        "app_rows": app_rows,
        "diff_rows": diff_rows,
        "type3_term_hits": term_hits,
    }
    summary = {
        "bundle_counts": {b: len(rows_by_bundle[b]) for b in BUNDLES},
        "app_counts": {b: len(app_rows[b]) for b in BUNDLES},
        "differing_app_entries": [r for r in diff_rows if not r["all_same"]],
        "type3_term_hits": term_hits,
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
