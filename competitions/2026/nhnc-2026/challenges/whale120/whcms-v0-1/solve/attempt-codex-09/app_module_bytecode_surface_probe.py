#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import signal
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "app_module_bytecode_surface_probe"
SRC = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
GENERATED = OUT / "generated_app_modules_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"

TERMS = [
    "readflag",
    "flag.txt",
    "/flag",
    "nhnc{",
    "child_process",
    "execsync",
    "execfile",
    "spawn",
    "system",
    "/debug",
    "/admin",
    "/sign-token",
    "/public-key",
    "/upload",
    "signer_secret",
    "uov_private",
    "settimeout",
    "setinterval",
    "worker_threads",
    "vm.",
    "function(",
]


def make_harness() -> None:
    src = SRC.read_text()
    src = src.replace(
        "const attempt = __dirname;",
        "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;",
        1,
    )
    src = src.replace(
        "const outDir = path.join(attempt, 'v8_server_real_deps_harness');",
        "const outDir = probeAttempt;",
        1,
    )
    src = src.replace(
        "      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');",
        "      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');\n"
        "      if (String(file).includes('uov_private.json')) return enc ? '{\"private\":\"dummy\"}\\n' : Buffer.from('{\"private\":\"dummy\"}\\n');",
        1,
    )
    prefix = src.split("\n(async () => {", 1)[0]
    custom = r"""

(async () => {
  const modules = [
    '/snapshot/chal/src/config.js',
    '/snapshot/chal/src/db.js',
    '/snapshot/chal/src/logger.js',
    '/snapshot/chal/src/auth.js',
    '/snapshot/chal/src/token.js',
    '/snapshot/chal/src/signer.js',
    '/snapshot/chal/src/crypto/uov.js',
    '/snapshot/chal/src/server.js',
  ];
  const loadResults = [];
  for (const m of modules) {
    try {
      const exp = loadAny(m);
      loadResults.push({
        module: m,
        ok: true,
        exportType: typeof exp,
        keys: exp && typeof exp === 'object' ? Object.keys(exp) : [],
      });
    } catch (e) {
      loadResults.push({ module: m, ok: false, error: e && (e.stack || e.message) || String(e) });
    }
  }
  const routeSummary = capturedApp && capturedApp._router
    ? capturedApp._router.stack.filter((l) => l.route).map((l) => ({ path: l.route.path, methods: l.route.methods, stack: l.route.stack.length }))
    : [];
  const report = { loadResults, routeSummary, requireLog, fsLog, dbLog, fetchLog };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify({ loadResults, routeSummary, requireCount: requireLog.length, fsCount: fsLog.length, dbCount: dbLog.length, fetchCount: fetchLog.length }, null, 2));
})();
"""
    OUT.mkdir(parents=True, exist_ok=True)
    GENERATED.write_text(prefix + custom)


def run_dump() -> tuple[int, str]:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    gen_in_work = Path("/work") / GENERATED.relative_to(CHAL)
    stdout_path = OUT / "stdout.txt"
    stderr_path = OUT / "stderr.txt"
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "-w",
        "/work",
        "-e",
        "PKG_EXECPATH=PKG_INVOKE_NODEJS",
        "--entrypoint",
        "/app/bin/whcms-web",
        IMAGE,
        "--print-bytecode",
        "--print-bytecode-filter=*",
        str(gen_in_work),
    ]
    with stdout_path.open("wb") as out, stderr_path.open("wb") as err:
        proc = subprocess.Popen(cmd, cwd=str(CHAL), env=env, stdout=out, stderr=err)
        try:
            proc.wait(timeout=140)
        except subprocess.TimeoutExpired:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            return 124, "timeout"
    return proc.returncode or 0, "finished"


def contexts(text: str, term: str, limit: int = 8) -> list[str]:
    rows = []
    low = text.lower()
    needle = term.lower()
    start = 0
    while len(rows) < limit:
        idx = low.find(needle, start)
        if idx < 0:
            break
        rows.append(text[max(0, idx - 280) : min(len(text), idx + len(term) + 280)])
        start = idx + len(term)
    return rows


def main() -> int:
    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    make_harness()
    rc, status = run_dump()
    out_text = (OUT / "stdout.txt").read_text(errors="replace") if (OUT / "stdout.txt").exists() else ""
    err_text = (OUT / "stderr.txt").read_text(errors="replace") if (OUT / "stderr.txt").exists() else ""
    report_path = OUT / "report.json"
    runtime_report = json.loads(report_path.read_text()) if report_path.exists() else {}
    combined = out_text + "\nSTDERR\n" + err_text
    # Drop obvious generated-harness path/name noise before counting risky terms.
    scrubbed = re.sub(r"app_module_bytecode_surface_probe|generated_app_modules_harness|HARNESS_[A-Z_]+", "", combined, flags=re.I)
    headers = re.findall(r"\[generated bytecode for function: ([^\]]+)\]", out_text)
    term_hits = {term: scrubbed.lower().count(term) for term in TERMS}
    summary = {
        "returncode": rc,
        "status": status,
        "stdout_bytes": (OUT / "stdout.txt").stat().st_size if (OUT / "stdout.txt").exists() else 0,
        "stderr_bytes": (OUT / "stderr.txt").stat().st_size if (OUT / "stderr.txt").exists() else 0,
        "bytecode_function_count": len(headers),
        "function_header_sample": headers[:120],
        "loadResults": runtime_report.get("loadResults"),
        "routeSummary": runtime_report.get("routeSummary"),
        "term_hits": term_hits,
        "high_signal_contexts": {
            term: contexts(scrubbed, term)
            for term in ["readflag", "flag.txt", "/flag", "nhnc{", "child_process", "execsync", "execfile", "spawn", "/debug", "/admin"]
            if term_hits.get(term)
        },
        "stderr_tail": err_text[-3000:],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
