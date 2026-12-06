#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
SRC = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
OUT = ATTEMPT / "route_handler_metadata_probe"
GENERATED = OUT / "generated_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


INSERT = r"""
  const handlerMetadata = [];
  function recordHandler(routePath, routeMethod, idx, fn) {
    const rec = {
      routePath,
      routeMethod,
      idx,
      name: fn && fn.name || "",
      length: fn && fn.length,
      ctor: fn && fn.constructor && fn.constructor.name,
      own: fn ? Object.getOwnPropertyNames(fn) : [],
      sourceHead: fn ? String(fn).slice(0, 160) : "",
    };
    try { rec.scriptId = %FunctionGetScriptId(fn); } catch (e) { rec.scriptIdError = e && e.message || String(e); }
    try { rec.opt = %GetOptimizationStatus(fn); } catch (e) { rec.optError = e && e.message || String(e); }
    try {
      console.log("HANDLER_DEBUG_BEGIN " + JSON.stringify({routePath, routeMethod, idx, name: rec.name}));
      %DebugPrint(fn);
      console.log("HANDLER_DEBUG_END");
    } catch (e) {
      rec.debugError = e && e.message || String(e);
    }
    handlerMetadata.push(rec);
  }
  if (capturedApp && capturedApp._router) {
    for (const layer of capturedApp._router.stack) {
      if (!layer.route) continue;
      for (const st of layer.route.stack) {
        recordHandler(layer.route.path, Object.keys(layer.route.methods || {}).join(","), handlerMetadata.length, st.handle);
      }
    }
  }
"""


def make_generated() -> None:
    src = SRC.read_text()
    src = src.replace("const attempt = __dirname;", "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;")
    src = src.replace("const outDir = path.join(attempt, 'v8_server_real_deps_harness');", "const outDir = probeAttempt;")
    marker = "  const report = { loadError, routeSummary,"
    if marker not in src:
        raise RuntimeError("insertion marker not found")
    src = src.replace(marker, INSERT + "\n" + marker.replace("routeSummary,", "routeSummary, handlerMetadata,"), 1)
    OUT.mkdir(parents=True, exist_ok=True)
    GENERATED.write_text(src)


def parse_debug_blocks(stdout: str) -> list[dict]:
    blocks = []
    parts = stdout.split("HANDLER_DEBUG_BEGIN ")
    for part in parts[1:]:
        first, _, rest = part.partition("\n")
        body, _, _tail = rest.partition("HANDLER_DEBUG_END")
        try:
            meta = json.loads(first)
        except Exception:
            meta = {"raw": first}
        rec = {"meta": meta, "debug_head": body[:3000]}
        m = re.search(r"shared_info: .*<SharedFunctionInfo ([^>]+)>", body)
        if m:
            rec["shared_info"] = m.group(1)
        m = re.search(r"formal_parameter_count: (\d+)", body)
        if m:
            rec["formal_parameter_count"] = int(m.group(1))
        m = re.search(r"kind: ([^\n]+)", body)
        if m:
            rec["kind"] = m.group(1).strip()
        m = re.search(r"bytecode: .*<BytecodeArray\[(\d+)\]>", body)
        if m:
            rec["bytecode_len"] = int(m.group(1))
        blocks.append(rec)
    return blocks


def main() -> int:
    make_generated()
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    gen_in_work = Path("/work") / GENERATED.relative_to(CHAL)
    proc = subprocess.run(
        [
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
            "--allow-natives-syntax",
            str(gen_in_work),
        ],
        cwd=str(CHAL),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=90,
    )
    (OUT / "stdout.txt").write_text(proc.stdout)
    (OUT / "stderr.txt").write_text(proc.stderr)
    report_path = OUT / "report.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else {}
    debug_blocks = parse_debug_blocks(proc.stdout)
    (OUT / "debug_blocks.json").write_text(json.dumps(debug_blocks, indent=2) + "\n")
    handler_metadata = report.get("handlerMetadata", [])
    summary = {
        "returncode": proc.returncode,
        "stderr_tail": proc.stderr[-2000:],
        "routeSummary": report.get("routeSummary"),
        "handler_count": len(handler_metadata),
        "handlers": [
            {
                "routePath": h.get("routePath"),
                "routeMethod": h.get("routeMethod"),
                "idx": h.get("idx"),
                "name": h.get("name"),
                "length": h.get("length"),
                "ctor": h.get("ctor"),
                "scriptId": h.get("scriptId"),
                "sourceHead": h.get("sourceHead"),
            }
            for h in handler_metadata
        ],
        "debug_blocks": [
            {
                "meta": b.get("meta"),
                "shared_info": b.get("shared_info"),
                "formal_parameter_count": b.get("formal_parameter_count"),
                "kind": b.get("kind"),
                "bytecode_len": b.get("bytecode_len"),
            }
            for b in debug_blocks
        ],
        "flag_or_sink_terms": {
            term: (proc.stdout + proc.stderr + json.dumps(report)) .lower().count(term)
            for term in ["readflag", "flag.txt", "child_process", "exec", "spawn", "sendfile", "/upload", "/public-key", "/sign-token"]
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
