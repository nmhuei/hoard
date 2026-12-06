#!/usr/bin/env python3
import json
import sqlite3
import zipfile
from pathlib import Path


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "content_source_inventory"
OUT.mkdir(exist_ok=True)


def text_preview(data, n=2000):
    return data[:n].decode("utf-8", "replace")


def main():
    report = {"zip_text": {}, "runtime_files": {}, "db": {}}
    zpath = CHAL / "handout" / "dist.zip"
    with zipfile.ZipFile(zpath) as zf:
        for name in zf.namelist():
            if name.endswith("/"):
                continue
            if not any(name.startswith(prefix) for prefix in ("dist/views/", "dist/public/", "dist/entrypoint.sh", "dist/docker-compose.yml", "dist/Dockerfile", "dist/readflag.c")):
                continue
            data = zf.read(name)
            report["zip_text"][name] = {
                "size": len(data),
                "preview": text_preview(data),
                "interesting_counts": {s: text_preview(data, 20000).lower().count(s) for s in ["flag", "token", "admin", "whale", "reader", "upload", "sign"]},
            }
    run0 = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in ["data/admin-note.txt", "logs/uov-selftest.log", "config/uov_meta.json"]:
        p = run0 / rel
        if p.exists():
            data = p.read_bytes()
            report["runtime_files"][rel] = {"size": len(data), "preview": text_preview(data, 4000)}
    dbp = run0 / "data" / "whcms.sqlite"
    if dbp.exists():
        db = sqlite3.connect(dbp)
        db.row_factory = sqlite3.Row
        tables = [r[0] for r in db.execute("select name from sqlite_master where type='table' order by name")]
        report["db"]["tables"] = tables
        for t in tables:
            rows = []
            for row in db.execute(f"select * from {t} limit 20"):
                rows.append({k: row[k] for k in row.keys()})
            report["db"][t] = rows
        db.close()
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    summary = {
        "zip_files": list(report["zip_text"].keys()),
        "runtime_files": report["runtime_files"],
        "db_tables": report["db"].get("tables", []),
        "db_posts": report["db"].get("posts", []),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
