#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "outer_wrapper_controlflow_audit"
TARGET = ATTEMPT / "handout_peek.tCNkO9" / "dist" / "bin" / "whws"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run_box(command: str, timeout: int = 180) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(BOX), str(CHAL), "bash", "-lc", command],
        cwd=CHAL,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def write_cmd(name: str, command: str, timeout: int = 180) -> dict:
    cp = run_box(command, timeout=timeout)
    (OUT / name).write_text(cp.stdout)
    if cp.stderr:
        (OUT / f"{name}.stderr").write_text(cp.stderr)
    return {
        "returncode": cp.returncode,
        "stdout_bytes": len(cp.stdout.encode()),
        "stderr_bytes": len(cp.stderr.encode()),
    }


def extract_calls(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        if "call" not in line:
            continue
        m = re.search(r"0x([0-9a-f]+).*call\s+([A-Za-z0-9_.$@+-]+)", line)
        if m:
            rows.append({"addr": int(m.group(1), 16), "target": m.group(2), "line": line.strip()})
    return rows


def context(lines: list[str], needle: str, before: int = 8, after: int = 12) -> list[str]:
    out: list[str] = []
    for i, line in enumerate(lines):
        if needle in line:
            start = max(0, i - before)
            end = min(len(lines), i + after + 1)
            out.extend(lines[start:end])
            out.append("")
    return out


def parse_main(main_text: str) -> dict:
    lines = main_text.splitlines()
    interesting = {}
    for needle in ["sym.imp.syscall", "sym.imp.mkstemp", "fcn.00001be0", "fcn.00001c50", "sym.imp.fexecve", "sym.imp.getenv"]:
        interesting[needle] = context(lines, needle)
    return {
        "calls": extract_calls(main_text),
        "contexts": interesting,
        "has_memfd_syscall_0x13f": "mov edi, 0x13f" in main_text and "sym.imp.syscall" in main_text,
        "fallback_tmp_template": "/tmp/.whws.XXXXX" in main_text,
        "payload_sizes_seen": sorted(set(re.findall(r"0x[0-9a-f]+", main_text)) & {"0x13f00", "0x5f32"}),
    }


def summarize_helper(name: str, text: str) -> dict:
    strings = []
    for s in ["/proc/self/status", "/proc/self/maps", "LD_PRELOAD", "LD_AUDIT", "TracerPid"]:
        if s in text:
            strings.append(s)
    return {
        "name": name,
        "calls": extract_calls(text),
        "strings": strings,
        "returns_nonzero_context": context(text.splitlines(), "mov eax, 1", 5, 8)
        + context(text.splitlines(), "mov eax, 0x1", 5, 8),
    }


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    if not TARGET.exists():
        raise FileNotFoundError(TARGET)

    target = "/work/" + rel(TARGET)
    commands = {
        "imports.txt": f"rabin2 -i {target}",
        "sections.txt": f"rabin2 -S {target}",
        "main_pdf.txt": f"r2 -2 -q -e scr.color=false -A -c 's main; pdf' {target}",
        "main_pdc.txt": f"r2 -2 -q -e scr.color=false -A -c 's main; pdc' {target}",
        "helper_1ab0_pdf.txt": f"r2 -2 -q -e scr.color=false -A -c 's 0x1ab0; pdf' {target}",
        "helper_1a80_pdf.txt": f"r2 -2 -q -e scr.color=false -A -c 's 0x1a80; pdf' {target}",
        "helper_1be0_pdf.txt": f"r2 -2 -q -e scr.color=false -A -c 's 0x1be0; pdf' {target}",
        "helper_1c50_pdf.txt": f"r2 -2 -q -e scr.color=false -A -c 's 0x1c50; pdf' {target}",
        "xrefs_fexecve.txt": f"r2 -2 -q -e scr.color=false -A -c 'axt sym.imp.fexecve' {target}",
        "xrefs_syscall.txt": f"r2 -2 -q -e scr.color=false -A -c 'axt sym.imp.syscall' {target}",
        "xrefs_getenv.txt": f"r2 -2 -q -e scr.color=false -A -c 'axt sym.imp.getenv' {target}",
    }
    command_status = {name: write_cmd(name, cmd) for name, cmd in commands.items()}
    main_pdf = (OUT / "main_pdf.txt").read_text()
    helper_summaries = {
        "anti_env_debug_1ab0": summarize_helper("anti_env_debug_1ab0", (OUT / "helper_1ab0_pdf.txt").read_text()),
        "keystream_1a80": summarize_helper("keystream_1a80", (OUT / "helper_1a80_pdf.txt").read_text()),
        "write_payload_1be0": summarize_helper("write_payload_1be0", (OUT / "helper_1be0_pdf.txt").read_text()),
        "exec_payload_1c50": summarize_helper("exec_payload_1c50", (OUT / "helper_1c50_pdf.txt").read_text()),
    }
    imports = (OUT / "imports.txt").read_text()
    summary = {
        "target": rel(TARGET),
        "command_status": command_status,
        "import_names": re.findall(r"\b(getenv|fexecve|syscall|mkstemp|fchmod|write|mprotect|mmap|fopen|fgets|prctl|unlink|close)\b", imports),
        "main": parse_main(main_pdf),
        "helpers": helper_summaries,
        "xrefs": {
            "fexecve": (OUT / "xrefs_fexecve.txt").read_text().strip().splitlines(),
            "syscall": (OUT / "xrefs_syscall.txt").read_text().strip().splitlines(),
            "getenv": (OUT / "xrefs_getenv.txt").read_text().strip().splitlines(),
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(
        json.dumps(
            {
                "imports": summary["import_names"],
                "has_memfd_syscall_0x13f": summary["main"]["has_memfd_syscall_0x13f"],
                "fallback_tmp_template": summary["main"]["fallback_tmp_template"],
                "helper_strings": {k: v["strings"] for k, v in helper_summaries.items()},
                "fexecve_xrefs": summary["xrefs"]["fexecve"],
                "syscall_xrefs": summary["xrefs"]["syscall"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
