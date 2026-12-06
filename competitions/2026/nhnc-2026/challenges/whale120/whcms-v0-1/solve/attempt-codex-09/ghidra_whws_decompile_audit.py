#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "ghidra_whws_decompile_audit"
INNER = CHAL / "solve" / "attempt-codex-06" / "whws_inner.elf"
GHIDRA = Path("/Users/jeromequeck/CTF/tools/ghidra")
IMAGE = os.environ.get("GHIDRA_DOCKER_IMAGE", "eclipse-temurin:21-jdk")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


JAVA_SCRIPT = r"""
// Export all decompiled functions from the current program.
// @category WhCMS
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.File;
import java.io.PrintWriter;

public class ExportWhwsDecompile extends GhidraScript {
  @Override
  public void run() throws Exception {
    String[] args = getScriptArgs();
    if (args.length < 1) {
      println("missing output path");
      return;
    }
    File out = new File(args[0]);
    DecompInterface ifc = new DecompInterface();
    ifc.openProgram(currentProgram);
    try (PrintWriter pw = new PrintWriter(out)) {
      FunctionIterator funcs = currentProgram.getListing().getFunctions(true);
      while (funcs.hasNext() && !monitor.isCancelled()) {
        Function f = funcs.next();
        pw.println("===== FUNCTION " + f.getName() + " " + f.getEntryPoint() + " =====");
        DecompileResults res = ifc.decompileFunction(f, 45, monitor);
        if (res != null && res.decompileCompleted() && res.getDecompiledFunction() != null) {
          pw.println(res.getDecompiledFunction().getC());
        } else {
          pw.println("/* DECOMPILE_FAILED " + (res == null ? "null" : res.getErrorMessage()) + " */");
        }
      }
    }
    ifc.dispose();
  }
}
"""


TERMS = [
    "system(",
    "exec",
    "popen",
    "open(",
    "fopen",
    "read(",
    "write(",
    "accept(",
    "fork(",
    "getenv",
    "chmod",
    "unlink",
    "/flag",
    "flag.txt",
    "readflag",
    "NHNC{",
    "auth",
    "process",
    "admin",
    "whale",
    "member",
    "not allowed",
    "unknown type",
]


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def write_script() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / "ExportWhwsDecompile.java").write_text(JAVA_SCRIPT)


def run_ghidra() -> dict:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{GHIDRA}:/ghidra:ro",
        "-w",
        "/work",
        "-e",
        f"HOME=/work/{rel(OUT / 'home')}",
        IMAGE,
        "bash",
        "-lc",
        "set -euo pipefail; "
        "java -version >/work/" + rel(OUT / "java.version.txt") + " 2>&1; "
        "rm -rf /work/" + rel(OUT / "project") + "; "
        "mkdir -p /work/" + rel(OUT / "project") + "; "
        "/ghidra/support/analyzeHeadless /work/" + rel(OUT / "project") + " WhcmsWhws "
        "-import /work/" + rel(INNER) + " -overwrite "
        "-analysisTimeoutPerFile 180 "
        "-scriptPath /work/" + rel(OUT) + " "
        "-postScript ExportWhwsDecompile.java /work/" + rel(OUT / "decompiled.c") + " "
        ">/work/" + rel(OUT / "ghidra.stdout.txt") + " "
        "2>/work/" + rel(OUT / "ghidra.stderr.txt"),
    ]
    proc = subprocess.run(cmd, cwd=str(CHAL), env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=360)
    (OUT / "docker.stdout.txt").write_text(proc.stdout)
    (OUT / "docker.stderr.txt").write_text(proc.stderr)
    (OUT / "exit_code.txt").write_text(str(proc.returncode) + "\n")
    return {"returncode": proc.returncode, "stdout": proc.stdout[-2000:], "stderr": proc.stderr[-4000:]}


def contexts(text: str, needle: str, limit: int = 12, span: int = 500) -> list[str]:
    rows = []
    low = text.lower()
    n = needle.lower()
    start = 0
    while len(rows) < limit:
        idx = low.find(n, start)
        if idx < 0:
            break
        rows.append(text[max(0, idx - span) : min(len(text), idx + len(needle) + span)])
        start = idx + len(needle)
    return rows


def function_blocks(text: str) -> list[tuple[str, str]]:
    parts = re.split(r"(?m)^===== FUNCTION ", text)
    out: list[tuple[str, str]] = []
    for part in parts[1:]:
        header, _, body = part.partition(" =====\n")
        out.append((header.strip(), body))
    return out


def summarize(run_info: dict) -> dict:
    dec_path = OUT / "decompiled.c"
    dec = dec_path.read_text(errors="replace") if dec_path.exists() else ""
    blocks = function_blocks(dec)
    high_risk = []
    for header, body in blocks:
        low = body.lower()
        hits = [t for t in TERMS if t.lower() in low]
        if hits:
            high_risk.append({
                "function": header,
                "hits": hits,
                "head": body[:1200],
            })
    system_blocks = [
        {"function": header, "body": body[:7000]}
        for header, body in blocks
        if "system(" in body
    ]
    term_counts = {t: dec.lower().count(t.lower()) for t in TERMS}
    summary = {
        "run": run_info,
        "inner": str(INNER.relative_to(CHAL)),
        "ghidra_available": GHIDRA.exists(),
        "decompiled_exists": dec_path.exists(),
        "decompiled_bytes": dec_path.stat().st_size if dec_path.exists() else 0,
        "function_count": len(blocks),
        "term_counts": term_counts,
        "system_blocks": system_blocks,
        "high_risk_functions": high_risk[:80],
        "flag_contexts": {t: contexts(dec, t) for t in ["/flag", "flag.txt", "readflag", "NHNC{"] if term_counts.get(t, 0)},
        "system_contexts": contexts(dec, "system("),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main() -> int:
    write_script()
    if not INNER.exists():
        summary = {"error": f"missing inner elf: {INNER}"}
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 0
    if not GHIDRA.exists():
        summary = {"error": f"missing ghidra: {GHIDRA}"}
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
        return 0
    run_info = run_ghidra()
    summary = summarize(run_info)
    print(json.dumps(summary, indent=2)[:20000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
