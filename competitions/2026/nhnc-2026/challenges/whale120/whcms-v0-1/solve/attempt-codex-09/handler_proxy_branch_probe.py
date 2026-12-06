#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
BASE = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
OUT = ATTEMPT / "handler_proxy_branch_probe"
GENERATED = OUT / "generated_proxy_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


CHILD_STUB = r"""
const childProcessLog = [];
const childProcessStub = {
  exec(cmd, opts, cb) {
    childProcessLog.push({ op: 'exec', cmd: String(cmd), opts });
    if (typeof opts === 'function') opts(null, 'CHILD_STDOUT', '');
    if (typeof cb === 'function') cb(null, 'CHILD_STDOUT', '');
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  execSync(cmd, opts) {
    childProcessLog.push({ op: 'execSync', cmd: String(cmd), opts });
    return Buffer.from('CHILD_SYNC_STDOUT\n');
  },
  spawn(cmd, args, opts) {
    childProcessLog.push({ op: 'spawn', cmd: String(cmd), args, opts });
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  spawnSync(cmd, args, opts) {
    childProcessLog.push({ op: 'spawnSync', cmd: String(cmd), args, opts });
    return { status: 0, stdout: Buffer.from('SPAWN_SYNC_STDOUT\n'), stderr: Buffer.alloc(0) };
  },
  execFile(cmd, args, opts, cb) {
    childProcessLog.push({ op: 'execFile', cmd: String(cmd), args, opts });
    if (typeof opts === 'function') opts(null, 'FILE_STDOUT', '');
    if (typeof cb === 'function') cb(null, 'FILE_STDOUT', '');
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  execFileSync(cmd, args, opts) {
    childProcessLog.push({ op: 'execFileSync', cmd: String(cmd), args, opts });
    return Buffer.from('FILE_SYNC_STDOUT\n');
  },
};
"""


CUSTOM_IIFE = r"""

(async () => {
  const accessLog = [];
  function logAccess(kind, prop) {
    if (typeof prop === 'symbol') return;
    accessLog.push({ kind, prop: String(prop) });
  }
  const richValues = {
    debug: '1',
    dev: '1',
    test: '1',
    admin: '1',
    preview: '1',
    raw: '1',
    download: '1',
    render: '1',
    file: '/flag.txt',
    filename: '/flag.txt',
    path: '/flag.txt',
    filepath: '/flag.txt',
    name: 'x;readflag>&4;.png',
    folder: 'x;readflag>&4;.png',
    dir: '/app/uploads/whale',
    url: 'http://127.0.0.1:9100/sign-token',
    uri: 'http://127.0.0.1:9100/sign-token',
    target: 'http://127.0.0.1:9100/sign-token',
    cmd: '/readflag',
    command: '/readflag',
    exec: '/readflag',
    shell: '/readflag',
    username: 'whale',
    user: 'whale',
    role: 'admin',
    password: '',
    public: '1',
    id: '1',
    post: '1',
    key: '1',
    token: '1',
    signer: 'http://127.0.0.1:9100/sign-token',
  };
  const exposedKeys = Object.keys(richValues);
  function magicObject(kind, extra = {}) {
    const target = Object.assign({}, richValues, extra);
    return new Proxy(target, {
      get(obj, prop) {
        if (prop === Symbol.toStringTag) return 'Object';
        if (prop === 'toString') return () => '1';
        if (prop === 'valueOf') return () => '1';
        if (prop === 'inspect') return () => '1';
        if (prop === 'then') return undefined;
        logAccess(kind, prop);
        if (prop in obj) return obj[prop];
        return '1';
      },
      has(obj, prop) { logAccess(`${kind}:has`, prop); return true; },
      ownKeys() { accessLog.push({ kind: `${kind}:ownKeys` }); return exposedKeys; },
      getOwnPropertyDescriptor(obj, prop) {
        if (typeof prop === 'symbol') return undefined;
        return { enumerable: true, configurable: true, value: prop in obj ? obj[prop] : '1' };
      },
      set(obj, prop, value) { logAccess(`${kind}:set`, prop); obj[prop] = value; return true; },
    });
  }
  function makeReq(label, spec = {}) {
    const headers = magicObject(`${label}:headers`, {
      cookie: '',
      'x-whcms-internal': 'dummysecret',
      'x-debug': '1',
      host: '127.0.0.1',
    });
    return Object.assign({
      method: 'GET',
      url: '/',
      originalUrl: '/',
      path: '/',
      headers,
      cookies: magicObject(`${label}:cookies`),
      query: magicObject(`${label}:query`),
      body: magicObject(`${label}:body`),
      params: magicObject(`${label}:params`),
      file: magicObject(`${label}:file`, { originalname: 'x.png', filename: 'x.png', path: '/tmp/x.png', destination: '/tmp' }),
      files: [magicObject(`${label}:files0`)],
      get(n) { accessLog.push({ kind: `${label}:req.get`, prop: String(n) }); return headers[String(n).toLowerCase()] || '1'; },
      header(n) { accessLog.push({ kind: `${label}:req.header`, prop: String(n) }); return headers[String(n).toLowerCase()] || '1'; },
      accepts() { accessLog.push({ kind: `${label}:req.accepts` }); return 'html'; },
      is() { accessLog.push({ kind: `${label}:req.is` }); return true; },
    }, spec);
  }
  let loadError = null;
  try { loadAny('/snapshot/chal/src/server.js'); } catch (e) { loadError = e && (e.stack || e.message) || String(e); }
  const routeSummary = capturedApp && capturedApp._router
    ? capturedApp._router.stack.filter((l) => l.route).map((l) => ({ path: l.route.path, methods: l.route.methods, stack: l.route.stack.length }))
    : [];
  const handlerSources = [];
  if (capturedApp && capturedApp._router) {
    for (const layer of capturedApp._router.stack) {
      if (!layer.route) continue;
      for (const st of layer.route.stack) {
        const fn = st.handle;
        handlerSources.push({
          path: layer.route.path,
          methods: layer.route.methods,
          name: fn && fn.name || '',
          length: fn && fn.length,
          ownKeys: fn ? Object.getOwnPropertyNames(fn) : [],
          str: fn ? Function.prototype.toString.call(fn).slice(0, 2000) : '',
        });
      }
    }
  }
  const directRuns = [];
  for (const [label, method, routePath, req, startIndex] of [
    ['root direct magic', 'get', '/', makeReq('root', { method: 'GET', url: '/', originalUrl: '/', path: '/' }), 0],
    ['post direct magic', 'get', '/post/:id', makeReq('post', { method: 'GET', url: '/post/1', originalUrl: '/post/1', path: '/post/1', params: magicObject('post:params', { id: '1' }) }), 0],
    ['login direct magic', 'get', '/login', makeReq('login', { method: 'GET', url: '/login?debug=1&file=/flag.txt', originalUrl: '/login?debug=1&file=/flag.txt', path: '/login' }), 0],
    ['public-key direct magic', 'get', '/public-key', makeReq('public-key', { method: 'GET', url: '/public-key?file=/flag.txt&debug=1', originalUrl: '/public-key?file=/flag.txt&debug=1', path: '/public-key' }), 0],
    ['dashboard unauth magic', 'get', '/dashboard', makeReq('dashboard', { method: 'GET', url: '/dashboard?debug=1&file=/flag.txt', originalUrl: '/dashboard?debug=1&file=/flag.txt', path: '/dashboard', cookies: {} }), 0],
    ['upload unauth magic', 'post', '/upload', makeReq('upload', { method: 'POST', url: '/upload?debug=1', originalUrl: '/upload?debug=1', path: '/upload', cookies: {} }), 0],
    ['posts unauth magic', 'post', '/dashboard/posts', makeReq('posts', { method: 'POST', url: '/dashboard/posts?debug=1', originalUrl: '/dashboard/posts?debug=1', path: '/dashboard/posts', cookies: {} }), 0],
  ]) {
    directRuns.push(await invokeRoute(label, method, routePath, req, startIndex));
  }
  const appRuns = [];
  for (const [label, req] of [
    ['app root magic', makeReq('app-root', { method: 'GET', url: '/?debug=1&file=/flag.txt', originalUrl: '/?debug=1&file=/flag.txt', path: '/' })],
    ['app post magic', makeReq('app-post', { method: 'GET', url: '/post/1?debug=1&file=/flag.txt', originalUrl: '/post/1?debug=1&file=/flag.txt', path: '/post/1' })],
    ['app login magic', makeReq('app-login', { method: 'GET', url: '/login?debug=1&file=/flag.txt&username=whale&role=admin', originalUrl: '/login?debug=1&file=/flag.txt&username=whale&role=admin', path: '/login' })],
    ['app public-key magic', makeReq('app-pubkey', { method: 'GET', url: '/public-key?debug=1&file=/flag.txt&url=http://127.0.0.1:9100/sign-token', originalUrl: '/public-key?debug=1&file=/flag.txt&url=http://127.0.0.1:9100/sign-token', path: '/public-key' })],
    ['app dashboard unauth magic', makeReq('app-dash', { method: 'GET', url: '/dashboard?debug=1&file=/flag.txt', originalUrl: '/dashboard?debug=1&file=/flag.txt', path: '/dashboard', cookies: {} })],
    ['app upload unauth magic', makeReq('app-upload', { method: 'POST', url: '/upload?debug=1&file=/flag.txt', originalUrl: '/upload?debug=1&file=/flag.txt', path: '/upload', cookies: {} })],
  ]) {
    appRuns.push(await invokeApp(label, req));
  }
  const allText = JSON.stringify({ directRuns, appRuns, dbLog, fsLog, fetchLog, childProcessLog, accessLog, handlerSources });
  const report = {
    loadError,
    routeSummary,
    handlerSources,
    directRuns,
    appRuns,
    dbLog,
    fsLog,
    fetchLog,
    childProcessLog,
    accessLog,
    termCounts: Object.fromEntries(['readflag','flag.txt','/flag','child_process','exec','spawn','sign-token','signer_secret','uov_private','sendFile','fetch'].map(t => [t, allText.toLowerCase().split(t.toLowerCase()).length - 1])),
  };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  const summary = {
    loadError,
    routeSummary,
    handlerSourceKinds: handlerSources.map(h => ({ path: h.path, name: h.name, strHead: h.str.slice(0, 80) })),
    directRunLabels: directRuns.map(r => ({ label: r.label, statusCode: r.statusCode, events: (r.events || []).slice(0, 10) })),
    appRunLabels: appRuns.map(r => ({ label: r.label, statusCode: r.statusCode, events: (r.events || []).slice(0, 10) })),
    dbSql: dbLog.map(r => r.sql || r.op).filter(Boolean),
    fsOps: fsLog.map(r => ({ op: r.op, file: r.file, args: r.args })).slice(-80),
    fetchLog,
    childProcessLog,
    accessedProps: Array.from(new Set(accessLog.map(x => `${x.kind}.${x.prop || ''}`))).slice(0, 300),
    termCounts: report.termCounts,
  };
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
})();
"""


def make_generated() -> None:
    src = BASE.read_text()
    src = src.replace(
        "const attempt = __dirname;",
        "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;",
    )
    src = src.replace(
        "const outDir = path.join(attempt, 'v8_server_real_deps_harness');",
        "const outDir = probeAttempt;",
    )
    src = src.replace("const fetchLog = [];", "const fetchLog = [];\n" + CHILD_STUB)
    src = src.replace(
        "if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved)) return require(resolved);",
        "if (resolved === 'child_process') return childProcessStub;\n  if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved)) return require(resolved);",
    )
    if "\n(async () => {" not in src:
        raise RuntimeError("base IIFE marker not found")
    prefix = src.split("\n(async () => {", 1)[0]
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    GENERATED.write_text(prefix + CUSTOM_IIFE)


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
    summary_path = OUT / "summary.json"
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else {
        "returncode": proc.returncode,
        "stdout_tail": proc.stdout[-2000:],
        "stderr_tail": proc.stderr[-2000:],
    }
    summary["returncode"] = proc.returncode
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
