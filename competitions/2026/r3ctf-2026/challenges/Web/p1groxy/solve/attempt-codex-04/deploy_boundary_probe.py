#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"


def run(cmd: list[str], cwd: Path = SRC) -> dict[str, object]:
    proc = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    return {"cmd": cmd, "returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}


def file_info(path: Path) -> dict[str, object]:
    try:
        st = path.stat()
        mode = stat.filemode(st.st_mode)
        return {
            "path": str(path),
            "exists": True,
            "mode": mode,
            "uid": st.st_uid,
            "gid": st.st_gid,
            "size": st.st_size,
            "is_symlink": path.is_symlink(),
            "realpath": str(path.resolve()),
        }
    except FileNotFoundError:
        return {"path": str(path), "exists": False}


def main() -> None:
    candidates = [
        SRC / "services/warehousehub/app/static/app.css",
        SRC / "services/warehousehub/app/app.py",
        SRC / "services/warehousehub/app/data",
        SRC / "services/proxy/bin/P1gROXY",
        Path("/flag.txt"),
        Path("/work/flag.txt"),
    ]
    dockerfile = (SRC / "Dockerfile").read_text()
    run_container = (SRC / "deploy/run-container.sh").read_text()
    run_local = (SRC / "deploy/run-local.sh").read_text()
    out = {
        "file_info": [file_info(p) for p in candidates],
        "dockerfile_flag_lines": [line for line in dockerfile.splitlines() if "flag" in line.lower() or "USER " in line or "WORKDIR" in line or "COPY" in line],
        "run_container": run_container,
        "run_local": run_local,
        "process_snapshot": run(["sh", "-lc", "id && pwd && find services/warehousehub/app -maxdepth 3 -type f -o -type l | sort | xargs -r ls -la"]),
        "flask_static_config": run([sys.executable, "-c", "import sys; sys.path.insert(0,'services/warehousehub'); from app.app import app; print(app.static_folder); print(app.static_url_path); print(app.root_path); print(app.instance_path)"]),
    }
    (ROOT / "deploy_boundary_results.json").write_text(json.dumps(out, indent=2, sort_keys=True))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
