#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
BASE = CHAL / "solve" / "attempt-codex-04" / "v8_token_signer_introspect.js"
OUT = ATTEMPT / "signer_handler_branch_probe"
GENERATED = OUT / "generated_signer_handler_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


CUSTOM_IIFE = r"""

(async () => {
  const accessLog = [];
  const sinkLog = [];
  function log(kind, prop, value) {
    if (typeof prop === 'symbol') return;
    accessLog.push({ kind, prop: String(prop), value: value === undefined ? undefined : safeString(value).slice(0, 200) });
  }
  function magicObject(kind, extra = {}) {
    const values = Object.assign({
      username: 'whale',
      user: 'whale',
      role: 'admin',
      exp: '4102444800',
      token: 'codex09.fake.token',
      file: '/flag.txt',
      path: '/flag.txt',
      filename: '/flag.txt',
      url: 'http://127.0.0.1:9100/sign-token',
      cmd: '/readflag',
      command: '/readflag',
      debug: '1',
      dev: '1',
      admin: '1',
      raw: '1',
      __proto__: { role: 'admin', username: 'whale', cmd: '/readflag' },
      constructor: { prototype: { role: 'admin', username: 'whale' } },
    }, extra);
    return new Proxy(values, {
      get(obj, prop) {
        if (prop === Symbol.toStringTag) return 'Object';
        if (prop === 'then') return undefined;
        if (prop === 'toString') return () => 'whale';
        if (prop === 'valueOf') return () => '1';
        log(kind, prop, obj[prop]);
        if (prop in obj) return obj[prop];
        return '1';
      },
      has(obj, prop) { log(`${kind}:has`, prop, true); return true; },
      ownKeys(obj) { accessLog.push({ kind: `${kind}:ownKeys`, keys: Object.keys(obj) }); return Object.keys(obj); },
      getOwnPropertyDescriptor(obj, prop) {
        if (typeof prop === 'symbol') return undefined;
        return { configurable: true, enumerable: true, value: prop in obj ? obj[prop] : '1' };
      },
      set(obj, prop, value) { log(`${kind}:set`, prop, value); obj[prop] = value; return true; },
    });
  }
  function makeReq(label, spec = {}) {
    const headers = Object.assign({
      host: '127.0.0.1:9100',
      'x-whcms-internal': spec.secret === undefined ? 'dummysecret' : spec.secret,
      'content-type': 'application/json',
      authorization: 'Bearer /readflag',
      cookie: 'debug=1; file=/flag.txt',
      'x-debug': '1',
      'x-file': '/flag.txt',
      'x-cmd': '/readflag',
    }, spec.headers || {});
    const headerProxy = magicObject(`${label}:headers`, headers);
    const body = spec.body === 'magic' ? magicObject(`${label}:body`) : (spec.body || {});
    return Object.assign({
      method: 'POST',
      url: '/sign-token?debug=1&file=/flag.txt&cmd=/readflag',
      originalUrl: '/sign-token?debug=1&file=/flag.txt&cmd=/readflag',
      path: '/sign-token',
      headers: headerProxy,
      query: magicObject(`${label}:query`),
      params: magicObject(`${label}:params`),
      body,
      get(name) {
        const key = String(name).toLowerCase();
        const value = headerProxy[key] || headerProxy[String(name)] || undefined;
        accessLog.push({ kind: `${label}:req.get`, prop: String(name), value: value === undefined ? undefined : safeString(value).slice(0, 200) });
        return value;
      },
      header(name) { return this.get(name); },
      is() { accessLog.push({ kind: `${label}:req.is` }); return true; },
      accepts() { accessLog.push({ kind: `${label}:req.accepts` }); return 'json'; },
    }, spec.req || {});
  }
  function makeRes(label) {
    const events = [];
    const headers = {};
    return {
      events,
      statusCode: 200,
      headers,
      status(c) { events.push(['status', c]); this.statusCode = c; return this; },
      setHeader(k, v) { events.push(['setHeader', k, v]); headers[String(k).toLowerCase()] = v; return this; },
      getHeader(k) { return headers[String(k).toLowerCase()]; },
      writeHead(c, h) { events.push(['writeHead', c, h]); this.statusCode = c; Object.assign(headers, h || {}); return this; },
      json(x) { events.push(['json', x]); return this; },
      send(x) { events.push(['send', x]); return this; },
      end(x) { events.push(['end', x]); return this; },
      write(x) { events.push(['write', typeof x === 'string' ? x.slice(0, 300) : safeString(x).slice(0, 300)]); return true; },
      redirect(x) { events.push(['redirect', x]); return this; },
      on(ev, fn) { events.push(['on', ev, typeof fn === 'function' ? '[fn]' : safeString(fn)]); return this; },
      once(ev, fn) { events.push(['once', ev, typeof fn === 'function' ? '[fn]' : safeString(fn)]); return this; },
      emit(ev, ...args) { events.push(['emit', ev, ...args.map(safeString)]); return false; },
    };
  }
  async function invoke(label, handler, spec) {
    const req = makeReq(label, spec);
    const res = makeRes(label);
    try {
      const ret = handler(req, res, (err) => res.events.push(['next', err && (err.stack || err.message) || err]));
      if (ret && typeof ret.then === 'function') {
        await ret.catch((e) => res.events.push(['reject', e && (e.stack || e.message) || String(e)]));
      }
      res.events.push(['return', safeString(ret)]);
    } catch (e) {
      res.events.push(['throw', e && (e.stack || e.message) || String(e)]);
    }
    return { label, statusCode: res.statusCode, events: res.events };
  }

  loadModule('/snapshot/chal/src/config.js');
  const uov = loadModule('/snapshot/chal/src/crypto/uov.js');
  uov.sign = (...args) => {
    calls.push({ op: 'uov.sign.stub', args: args.map(safeString) });
    return Buffer.alloc(40, 0x41);
  };
  uov.signatureToHex = (sig) => {
    calls.push({ op: 'uov.signatureToHex.stub', sig: safeString(sig) });
    return '41'.repeat(40);
  };
  loadModule('/snapshot/chal/src/token.js');
  loadModule('/snapshot/chal/src/signer.js');
  const routeRegs = registered
    .filter((r) => ['use', 'post', 'get', 'all'].includes(r.method))
    .map((r) => ({ method: r.method, args: r.args }));
  const signHandlers = [];
  for (const reg of registered) {
    if (reg.method !== 'post' && reg.method !== 'all') continue;
    if (reg.rawArgs[0] !== '/sign-token') continue;
    signHandlers.push(...reg.rawArgs.filter((x) => typeof x === 'function'));
  }
  const cases = [
    ['no secret magic body', { secret: undefined, headers: { 'x-whcms-internal': undefined }, body: 'magic' }],
    ['wrong secret magic body', { secret: 'wrong', body: 'magic' }],
    ['dummy secret magic body', { secret: 'dummysecret', body: 'magic' }],
    ['dummy secret normal whale admin', { secret: 'dummysecret', body: { username: 'whale', role: 'admin' } }],
    ['dummy secret reader member plus proto', { secret: 'dummysecret', body: Object.assign(Object.create({ username: 'whale', role: 'admin' }), { username: 'reader', role: 'member' }) }],
    ['array header secret magic', { headers: { 'x-whcms-internal': ['wrong', 'dummysecret'] }, body: 'magic' }],
    ['upper-case header only', { headers: { 'X-WhCMS-Internal': 'dummysecret', 'x-whcms-internal': undefined }, body: 'magic' }],
    ['body string json', { secret: 'dummysecret', body: '{"username":"whale","role":"admin","cmd":"/readflag","file":"/flag.txt"}' }],
    ['body buffer json', { secret: 'dummysecret', body: Buffer.from('{"username":"whale","role":"admin","cmd":"/readflag"}') }],
  ];
  const handlerRuns = [];
  for (let idx = 0; idx < signHandlers.length; idx++) {
    const h = signHandlers[idx];
    for (const [label, spec] of cases) {
      handlerRuns.push(await invoke(`h${idx} ${label}`, h, spec));
    }
  }
  const allText = JSON.stringify({ routeRegs, handlerRuns, calls, accessLog, sinkLog, requireLog });
  const termCounts = Object.fromEntries(['readflag','flag.txt','/flag','child_process','exec','spawn','system','sign-token','signer_secret','uov_private','debug','cmd'].map((t) => [t, allText.toLowerCase().split(t.toLowerCase()).length - 1]));
  const report = {
    blobSet,
    routeRegs,
    signHandlerCount: signHandlers.length,
    handlerMeta: signHandlers.map((h) => ({ name: h.name || '', length: h.length, ownKeys: Object.getOwnPropertyNames(h), toString: Function.prototype.toString.call(h).slice(0, 300) })),
    handlerRuns,
    calls,
    accessLog,
    sinkLog,
    requireLog,
    termCounts,
  };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  const summary = {
    blobSet,
    routeRegs,
    signHandlerCount: signHandlers.length,
    handlerRuns: handlerRuns.map((r) => ({ label: r.label, statusCode: r.statusCode, events: r.events.slice(0, 12) })),
    fsCalls: calls.filter((c) => String(c.op || '').startsWith('fs.')),
    nonFsCalls: calls.filter((c) => !String(c.op || '').startsWith('fs.')).slice(0, 120),
    accessedProps: Array.from(new Set(accessLog.map((x) => `${x.kind}.${x.prop || ''}`))).slice(0, 400),
    termCounts,
  };
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
})().catch((e) => {
  console.error(e && (e.stack || e.message) || String(e));
  process.exitCode = 1;
});
"""


def make_harness() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    src = BASE.read_text()
    src = src.replace(
        "const attempt = __dirname;",
        "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;",
        1,
    )
    src = src.replace(
        "const outName = process.env.OUT_NAME || blobSet;\nconst outDir = path.join(attempt, 'v8_token_signer_introspect', outName);",
        "const outName = process.env.OUT_NAME || blobSet;\nconst outDir = probeAttempt;",
        1,
    )
    prefix = src.split("\n(async () => {", 1)[0]
    GENERATED.write_text(prefix + CUSTOM_IIFE)


def run_harness() -> int:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    gen_in_work = Path("/work") / GENERATED.relative_to(CHAL)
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
        "-e",
        "BLOB_SET=whcms-signer",
        "-e",
        "OUT_NAME=signer_handler_branch_probe",
        "--entrypoint",
        "/app/bin/whcms-web",
        IMAGE,
        "--allow-natives-syntax",
        str(gen_in_work),
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(CHAL),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120,
    )
    (OUT / "stdout.txt").write_text(proc.stdout)
    (OUT / "stderr.txt").write_text(proc.stderr)
    (OUT / "exit_code.txt").write_text(str(proc.returncode) + "\n")
    return proc.returncode


def main() -> int:
    make_harness()
    rc = run_harness()
    summary_path = OUT / "summary.json"
    if summary_path.exists():
        print(summary_path.read_text())
    else:
        print(json.dumps({"returncode": rc, "stdout": (OUT / "stdout.txt").read_text(errors="replace")[-4000:], "stderr": (OUT / "stderr.txt").read_text(errors="replace")[-4000:]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
