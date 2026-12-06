#!/usr/bin/env python3
from pathlib import Path
import json
import shutil
import subprocess
import zipfile


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
ZIP = CHAL / "handout" / "dist.zip"
WORK = ATTEMPT / "work"
DIST_ROOT = WORK / "dist-extract"


def run(cmd):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def main():
    if DIST_ROOT.exists():
        shutil.rmtree(DIST_ROOT)
    DIST_ROOT.mkdir(parents=True)
    with zipfile.ZipFile(ZIP) as zf:
        zf.extractall(DIST_ROOT)

    files = []
    for p in sorted(DIST_ROOT.rglob("*")):
        rel = p.relative_to(DIST_ROOT)
        if p.is_file():
            st = p.stat()
            file_out = run(["file", "-b", str(p)])
            files.append({"path": str(rel), "size": st.st_size, "file": file_out.stdout.strip()})
        else:
            files.append({"path": str(rel) + "/", "size": 0, "file": "directory"})

    (WORK / "dist_inventory.json").write_text(json.dumps(files, indent=2))
    (WORK / "dist_files.txt").write_text(
        "\n".join(f"{item['path']}\t{item['size']}\t{item['file']}" for item in files) + "\n"
    )
    print(json.dumps({"extracted": str(DIST_ROOT), "files": len(files)}, indent=2))


if __name__ == "__main__":
    main()
