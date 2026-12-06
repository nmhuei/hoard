#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import subprocess
import zipfile
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "outer_whws_wrapper_static_audit"
ZIP_PATH = CHAL / "handout" / "dist.zip"
SANDBOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def run(cmd: list[str], timeout: int = 90) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=CHAL, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)


def box(command: str, timeout: int = 90) -> subprocess.CompletedProcess[str]:
    return run([str(SANDBOX), str(CHAL), "bash", "-lc", command], timeout=timeout)


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    whws = OUT / "whws"
    with zipfile.ZipFile(ZIP_PATH) as zf:
        whws.write_bytes(zf.read("dist/bin/whws"))
    os.chmod(whws, 0o755)

    target = f"/work/{rel(whws)}"
    commands = {
        "file.txt": f"file {target}",
        "readelf_h.txt": f"readelf -h {target}",
        "readelf_SW.txt": f"readelf -SW {target}",
        "readelf_l.txt": f"readelf -lW {target}",
        "readelf_dynsym.txt": f"readelf --dyn-syms -W {target}",
        "readelf_relocs.txt": f"readelf -rW {target}",
        "rabin_info.txt": f"rabin2 -I {target}",
        "rabin_imports.txt": f"rabin2 -i {target}",
        "rabin_sections.txt": f"rabin2 -S {target}",
        "rabin_strings.txt": f"rabin2 -zz {target}",
        "r2_symbols_xrefs.txt": (
            f"r2 -2 -A -q "
            f"-c 'afl' "
            f"-c 'ii' "
            f"-c 'izz~flag' "
            f"-c 'izz~read' "
            f"-c 'izz~exec' "
            f"-c 'izz~socket' "
            f"-c 'axt @ sym.imp.system' "
            f"-c 'axt @ sym.imp.execve' "
            f"-c 'axt @ sym.imp.fork' "
            f"-c 'axt @ sym.imp.memfd_create' "
            f"-c 'axt @ sym.imp.connect' "
            f"-c 'axt @ sym.imp.listen' "
            f"{target}"
        ),
        "r2_main_pd.txt": f"r2 -2 -A -q -c 's main' -c 'pdf' {target}",
        "objdump_import_calls.txt": (
            f"objdump -d -Mintel {target} | "
            "grep -E 'call.*@(plt|GLIBC)|syscall|memfd|exec|system|connect|listen|accept|open|read|write' | head -400"
        ),
    }

    outputs = {}
    for name, command in commands.items():
        cp = box(command)
        (OUT / name).write_text(cp.stdout + ("\n[stderr]\n" + cp.stderr if cp.stderr else ""), errors="replace")
        outputs[name] = {"returncode": cp.returncode, "stdout_bytes": len(cp.stdout), "stderr_bytes": len(cp.stderr)}

    strings = (OUT / "rabin_strings.txt").read_text(errors="replace")
    imports = (OUT / "rabin_imports.txt").read_text(errors="replace")
    xrefs = (OUT / "r2_symbols_xrefs.txt").read_text(errors="replace")
    needles = [
        "NHNC",
        "flag",
        "/flag",
        "readflag",
        "system",
        "exec",
        "socket",
        "connect",
        "listen",
        "accept",
        "memfd",
        "ptrace",
        "LD_",
        "SHELL",
        "SECRET",
    ]
    hits = {}
    blob = "\n".join([strings, imports, xrefs])
    for needle in needles:
        hits[needle] = blob.lower().count(needle.lower())
    suspicious_lines = []
    for line in blob.splitlines():
        low = line.lower()
        if any(n.lower() in low for n in needles):
            suspicious_lines.append(line)
    summary = {
        "target": rel(whws),
        "commands": outputs,
        "needle_counts": hits,
        "suspicious_lines": suspicious_lines[:300],
        "verdict": "wrapper_static_audit_complete_no_local_flag" if hits["NHNC"] == 0 and hits["/flag"] == 0 and hits["readflag"] == 0 else "needs_manual_review",
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
