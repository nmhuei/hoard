#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "env_gated_surface_probe"
SRC = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


VARIANTS = {
    "default": {},
    "debug_env": {
        "NODE_ENV": "development",
        "DEBUG": "1",
        "WHCMS_DEBUG": "1",
        "ENABLE_DEBUG": "1",
        "DEV": "1",
        "ADMIN_DEBUG": "1",
        "WHCMS_DEV_ROUTES": "1",
    },
}


def make_harness(label: str, env_values: dict[str, str]) -> Path:
    src = SRC.read_text()
    src = src.replace(
        "const attempt = __dirname;",
        "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;",
        1,
    )
    src = src.replace(
        "const outDir = path.join(attempt, 'v8_server_real_deps_harness');",
        f"const outDir = path.join(probeAttempt, {json.dumps(label)});",
        1,
    )
    src = src.replace(
        "      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');",
        "      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');\n"
        "      if (String(file).includes('uov_private.json')) return enc ? '{\"private\":\"dummy\"}\\n' : Buffer.from('{\"private\":\"dummy\"}\\n');",
        1,
    )
    src = src.replace(
        "const netStub = Object.assign({}, require('net'), { createServer: () => serverStub(), connect: () => serverStub(), createConnection: () => serverStub() });",
        "const netStub = Object.assign({}, require('net'), { createServer: () => serverStub(), connect: (...args) => (netLog.push({op:'connect', args: args.map(String)}), serverStub()), createConnection: (...args) => (netLog.push({op:'createConnection', args: args.map(String)}), serverStub()) });\n"
        "const netLog = [];\n"
        "const childProcessLog = [];\n"
        "const workerThreadLog = [];\n"
        "const childProcessStub = new Proxy({}, { get(_t, prop) { return (...args) => { childProcessLog.push({op:String(prop), args: args.map((x) => typeof x === 'string' ? x : `[${typeof x}]`)}); return Buffer.from(''); }; } });\n"
        "const workerThreadsStub = { Worker: function Worker(...args) { workerThreadLog.push({op:'Worker', args: args.map(String)}); return { on(){return this;}, once(){return this;}, postMessage(){}, terminate(){ return Promise.resolve(0); } }; } };",
        1,
    )
    src = src.replace(
        "  if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved)) return require(resolved);",
        "  if (resolved === 'child_process') return childProcessStub;\n"
        "  if (resolved === 'worker_threads') return workerThreadsStub;\n"
        "  if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder', 'timers', 'vm'].includes(resolved)) return require(resolved);",
        1,
    )
    prefix = src.split("\n(async () => {", 1)[0]
    custom = f"""

const envLog = [];
const envBacking = Object.assign({{}}, process.env, {json.dumps(env_values)});
process.env = new Proxy(envBacking, {{
  get(target, prop) {{
    envLog.push({{op:'get', key:String(prop)}});
    return target[prop];
  }},
  set(target, prop, value) {{
    envLog.push({{op:'set', key:String(prop), value:String(value)}});
    target[prop] = String(value);
    return true;
  }},
  has(target, prop) {{
    envLog.push({{op:'has', key:String(prop)}});
    return prop in target;
  }}
}});

(async () => {{
  const loadResults = [];
  for (const m of ['/snapshot/chal/src/config.js', '/snapshot/chal/src/logger.js', '/snapshot/chal/src/auth.js', '/snapshot/chal/src/token.js', '/snapshot/chal/src/signer.js', '/snapshot/chal/src/server.js']) {{
    try {{
      const exp = loadAny(m);
      loadResults.push({{module:m, ok:true, keys: exp && typeof exp === 'object' ? Object.keys(exp) : [], exportType: typeof exp}});
    }} catch (e) {{
      loadResults.push({{module:m, ok:false, error:e && (e.stack || e.message) || String(e)}});
    }}
  }}
  const mkReq = (url, method='GET') => {{
    const pathOnly = url.split('?')[0];
    return {{ method, url, originalUrl:url, path:pathOnly, headers:{{}}, cookies:{{}}, body:{{}}, query:{{}}, params:{{}}, get(n){{return this.headers[String(n).toLowerCase()];}}, header(n){{return this.get(n);}} }};
  }};
  const appRuns = [];
  for (const url of ['/debug', '/debug/routes', '/admin', '/readflag', '/flag.txt', '/env', '/routes', '/health', '/public-key']) {{
    appRuns.push(await invokeApp('app ' + url, mkReq(url)));
  }}
  const routeSummary = capturedApp && capturedApp._router ? capturedApp._router.stack.filter((l) => l.route).map((l) => ({{ path: l.route.path, methods: l.route.methods, stack: l.route.stack.length }})) : [];
  const report = {{ variant: {json.dumps(label)}, envValues: {json.dumps(env_values)}, envLog, loadResults, routeSummary, appRuns, requireLog, routeLog: routeLog.map((r) => ({{method:r.method,args:r.args}})), fsLog, fetchLog, netLog, childProcessLog, workerThreadLog }};
  fs.mkdirSync(outDir, {{ recursive: true }});
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\\n');
  console.log(JSON.stringify({{ variant: {json.dumps(label)}, routeSummary, loadResults, envReads: envLog.filter((x)=>x.op==='get').map((x)=>x.key), childProcessLog, workerThreadLog, netLog }}, null, 2));
}})();
"""
    out_js = OUT / f"generated_{label}.js"
    out_js.write_text(prefix + custom)
    return out_js


def docker_run(label: str, js: Path) -> dict:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    js_in_work = Path("/work") / js.relative_to(CHAL)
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
            str(js_in_work),
        ],
        cwd=str(CHAL),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=90,
    )
    variant_dir = OUT / label
    (variant_dir / "stdout.txt").write_text(proc.stdout)
    (variant_dir / "stderr.txt").write_text(proc.stderr)
    report_path = variant_dir / "report.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else {}
    report["returncode"] = proc.returncode
    report["stderr_tail"] = proc.stderr[-2000:]
    return report


def main() -> int:
    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    reports = {}
    for label, env_values in VARIANTS.items():
        js = make_harness(label, env_values)
        reports[label] = docker_run(label, js)
    def route_paths(rep: dict) -> list[str]:
        return [r.get("path") for r in rep.get("routeSummary", [])]
    summary = {
        "variants": {
            label: {
                "returncode": rep.get("returncode"),
                "loaded": rep.get("loadResults"),
                "route_paths": route_paths(rep),
                "env_get_keys": sorted({x.get("key") for x in rep.get("envLog", []) if x.get("op") == "get"}),
                "childProcessLog": rep.get("childProcessLog"),
                "workerThreadLog": rep.get("workerThreadLog"),
                "netLog": rep.get("netLog"),
                "debug_like_app_runs": [
                    {
                        "label": r.get("label"),
                        "statusCode": r.get("statusCode"),
                        "events": r.get("events", [])[:8],
                    }
                    for r in rep.get("appRuns", [])
                    if r.get("statusCode") != 404 or any("sendFile" in str(e) or "json" in str(e) or "redirect" in str(e) for e in r.get("events", []))
                ],
                "stderr_tail": rep.get("stderr_tail"),
            }
            for label, rep in reports.items()
        },
        "route_delta": sorted(set(route_paths(reports["debug_env"])) - set(route_paths(reports["default"]))),
    }
    (OUT / "report.json").write_text(json.dumps(reports, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
