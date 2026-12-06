#!/usr/bin/env python3
import json
import re
import zipfile
from pathlib import Path


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "dependency_static_metadata_probe"
OUT.mkdir(exist_ok=True)


def safe_json(data):
    try:
        return json.loads(data.decode("utf-8", "replace"))
    except Exception:
        return None


def main():
    report = {"packages": [], "static": {}, "source_map_refs": []}
    root = CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all" / "whcms-web"
    manifest_path = root / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(errors="replace"))
        for row in manifest.get("files", []):
            logical = row.get("logical") or row.get("path", "")
            if not logical.endswith("package.json"):
                continue
            # pkg extract rows can contain alternate records for the same VFS
            # path; type 1 is the file payload, type 3 is metadata.
            if str(row.get("type")) != "1":
                continue
            out = row.get("outfile", "")
            p = CHAL / out if not Path(out).is_absolute() else Path(out)
            if not p.exists() or p.stat().st_size > 200_000:
                continue
            obj = safe_json(p.read_bytes())
            if not isinstance(obj, dict):
                continue
            report["packages"].append({
                "logical": logical,
                "name": obj.get("name"),
                "version": obj.get("version"),
                "main": obj.get("main"),
                "scripts": obj.get("scripts"),
                "dependencies": obj.get("dependencies"),
            })
    with zipfile.ZipFile(CHAL / "handout" / "dist.zip") as zf:
        for name in zf.namelist():
            if not name.startswith("dist/public/") or name.endswith("/"):
                continue
            data = zf.read(name)
            txt = data.decode("utf-8", "replace")
            refs = re.findall(r"sourceMappingURL=([^\s*]+)", txt)
            urls = re.findall(r"(?:(?:https?:)?//|/)[A-Za-z0-9_./?&=%:-]+", txt)
            report["static"][name] = {
                "size": len(data),
                "sourceMappingURL": refs,
                "url_like_sample": urls[:50],
                "interesting_counts": {s: txt.lower().count(s) for s in ["token", "auth", "admin", "whale", "process", "upload", "debug", "map"]},
            }
            for ref in refs:
                report["source_map_refs"].append({"file": name, "ref": ref})
    risky_names = {"express", "multer", "body-parser", "cookie-parser", "qs", "busboy", "sqlite3", "undici"}
    selected = [p for p in report["packages"] if p.get("name") in risky_names]
    summary = {
        "package_count": len(report["packages"]),
        "selected_packages": selected,
        "source_map_refs": report["source_map_refs"],
        "static": report["static"],
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
