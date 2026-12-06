#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
BASE = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
OUT = ATTEMPT / "server_upgrade_event_probe"
GENERATED = OUT / "generated_upgrade_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


PRELUDE = r"""
const serverEventLog = [];
const netEventLog = [];
const capturedServers = [];
let upgradeRuns = [];

function safeArg(v) {
  if (typeof v === 'function') return `[fn ${v.name || '<anon>'}]`;
  if (Buffer.isBuffer(v)) return `[Buffer ${v.length} ${v.toString('latin1', 0, Math.min(v.length, 80))}]`;
  if (v && typeof v === 'object') {
    const out = {};
    for (const k of Object.keys(v).slice(0, 20)) {
      if (k === 'socket' || k === 'connection') out[k] = '[socket]';
      else if (typeof v[k] === 'function') out[k] = `[fn ${v[k].name || '<anon>'}]`;
      else if (Buffer.isBuffer(v[k])) out[k] = `[Buffer ${v[k].length}]`;
      else if (v[k] && typeof v[k] === 'object') out[k] = '[object]';
      else out[k] = v[k];
    }
    return out;
  }
  return v === undefined ? '[undefined]' : String(v);
}

function safeArgs(args) {
  return Array.from(args).map(safeArg);
}

function makeProbeSocket(label) {
  const sock = {
    label,
    destroyed: false,
    readable: true,
    writable: true,
    remoteAddress: '127.0.0.1',
    remotePort: 31337,
    localAddress: '127.0.0.1',
    localPort: 8080,
    events: [],
    on(ev, fn) { this.events.push(['on', ev, fn && fn.name || '<anon>']); return this; },
    once(ev, fn) { this.events.push(['once', ev, fn && fn.name || '<anon>']); return this; },
    off(ev, fn) { this.events.push(['off', ev, fn && fn.name || '<anon>']); return this; },
    removeListener(ev, fn) { this.events.push(['removeListener', ev, fn && fn.name || '<anon>']); return this; },
    emit(ev, ...args) { this.events.push(['emit', ev, ...safeArgs(args)]); return false; },
    write(data) {
      const text = Buffer.isBuffer(data) ? data.toString('latin1', 0, Math.min(data.length, 500)) : String(data).slice(0, 500);
      this.events.push(['write', text]);
      return true;
    },
    end(data) {
      const text = data === undefined ? '' : (Buffer.isBuffer(data) ? data.toString('latin1', 0, Math.min(data.length, 500)) : String(data).slice(0, 500));
      this.events.push(['end', text]);
      this.writable = false;
      return this;
    },
    destroy(err) { this.events.push(['destroy', err && (err.stack || err.message) || String(err || '')]); this.destroyed = true; return this; },
    pipe(dst) {
      this.events.push(['pipe', dst && (dst.label || dst.kind || dst.constructor && dst.constructor.name) || typeof dst]);
      if (dst && dst.events) dst.events.push(['pipedFrom', label]);
      return dst;
    },
    unpipe(dst) { this.events.push(['unpipe', dst && (dst.label || dst.kind) || typeof dst]); return this; },
    pause() { this.events.push(['pause']); return this; },
    resume() { this.events.push(['resume']); return this; },
    setTimeout(...args) { this.events.push(['setTimeout', ...safeArgs(args)]); return this; },
    setNoDelay(...args) { this.events.push(['setNoDelay', ...safeArgs(args)]); return this; },
    setKeepAlive(...args) { this.events.push(['setKeepAlive', ...safeArgs(args)]); return this; },
    cork() { this.events.push(['cork']); return this; },
    uncork() { this.events.push(['uncork']); return this; },
    address() { return { address: this.localAddress, port: this.localPort, family: 'IPv4' }; },
  };
  return sock;
}
"""

STUB_OLD = r"""function serverStub() {
  const s = { on() { return s; }, listen() { return s; }, close() { return s; } };
  return s;
}
const httpStub = Object.assign({}, require('http'), { createServer: () => serverStub() });
const netStub = Object.assign({}, require('net'), { createServer: () => serverStub(), connect: () => serverStub(), createConnection: () => serverStub() });
"""

STUB_NEW = r"""function serverStub(kind, createArgs = []) {
  const handlers = {};
  const s = {
    kind,
    createArgs: safeArgs(createArgs),
    handlers,
    on(ev, fn) {
      serverEventLog.push({ op: 'server.on', kind, ev: String(ev), fn: fn && (fn.name || '<anon>'), argc: fn && fn.length });
      (handlers[String(ev)] ||= []).push(fn);
      return s;
    },
    once(ev, fn) {
      serverEventLog.push({ op: 'server.once', kind, ev: String(ev), fn: fn && (fn.name || '<anon>'), argc: fn && fn.length });
      (handlers[String(ev)] ||= []).push(fn);
      return s;
    },
    emit(ev, ...args) {
      serverEventLog.push({ op: 'server.emit', kind, ev: String(ev), args: safeArgs(args) });
      for (const fn of handlers[String(ev)] || []) fn(...args);
      return !!(handlers[String(ev)] || []).length;
    },
    listen(...args) {
      serverEventLog.push({ op: 'server.listen', kind, args: safeArgs(args) });
      const cb = args.find((x) => typeof x === 'function');
      if (cb) process.nextTick(cb);
      return s;
    },
    close(cb) {
      serverEventLog.push({ op: 'server.close', kind });
      if (cb) process.nextTick(cb);
      return s;
    },
    address() { return { address: '127.0.0.1', port: 8080, family: 'IPv4' }; },
  };
  capturedServers.push(s);
  return s;
}

function makeNetClient(kind, createArgs = []) {
  const sock = makeProbeSocket(kind);
  sock.kind = kind;
  sock.createArgs = safeArgs(createArgs);
  const cb = Array.from(createArgs).find((x) => typeof x === 'function');
  if (cb) process.nextTick(cb);
  process.nextTick(() => sock.emit('connect'));
  return sock;
}

const httpStub = Object.assign({}, require('http'), {
  createServer: (...args) => {
    serverEventLog.push({ op: 'http.createServer', args: safeArgs(args) });
    return serverStub('http', args);
  }
});
const netStub = Object.assign({}, require('net'), {
  createServer: (...args) => {
    netEventLog.push({ op: 'net.createServer', args: safeArgs(args) });
    return serverStub('net', args);
  },
  connect: (...args) => {
    netEventLog.push({ op: 'net.connect', args: safeArgs(args) });
    return makeNetClient('net.connect', args);
  },
  createConnection: (...args) => {
    netEventLog.push({ op: 'net.createConnection', args: safeArgs(args) });
    return makeNetClient('net.createConnection', args);
  }
});
"""

UPGRADE_INSERT = r"""
  upgradeRuns = [];
  const upgradeSpecs = [
    { label: 'ws normal', url: '/ws', headers: { host: 'localhost', upgrade: 'websocket', connection: 'Upgrade', 'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==', 'sec-websocket-version': '13' }, head: '' },
    { label: 'ws query debug', url: '/ws?debug=1', headers: { host: 'localhost', upgrade: 'websocket', connection: 'Upgrade', 'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==', 'sec-websocket-version': '13' }, head: '' },
    { label: 'root websocket', url: '/', headers: { host: 'localhost', upgrade: 'websocket', connection: 'Upgrade', 'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==', 'sec-websocket-version': '13' }, head: '' },
    { label: 'debug websocket', url: '/debug', headers: { host: 'localhost', upgrade: 'websocket', connection: 'Upgrade', 'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==', 'sec-websocket-version': '13' }, head: '' },
    { label: 'ws custom upgrade', url: '/ws', headers: { host: 'localhost', upgrade: 'whcms', connection: 'Upgrade' }, head: '{"type":"process","folder":"x"}' },
    { label: 'ws no upgrade header', url: '/ws', headers: { host: 'localhost', connection: 'keep-alive' }, head: '' },
    { label: 'ws encoded dotdot', url: '/ws/%2e%2e/debug', headers: { host: 'localhost', upgrade: 'websocket', connection: 'Upgrade', 'sec-websocket-key': 'dGhlIHNhbXBsZSBub25jZQ==', 'sec-websocket-version': '13' }, head: '' },
  ];
  for (let si = 0; si < capturedServers.length; si++) {
    const srv = capturedServers[si];
    const handlers = srv.handlers.upgrade || [];
    for (let hi = 0; hi < handlers.length; hi++) {
      for (const spec of upgradeSpecs) {
        const socket = makeProbeSocket(`upgrade-${si}-${hi}-${spec.label}`);
        const req = {
          method: 'GET',
          url: spec.url,
          originalUrl: spec.url,
          headers: spec.headers,
          socket,
          connection: socket,
          getHeader(n) { return this.headers[String(n).toLowerCase()]; },
          on(ev, fn) { socket.events.push(['req.on', ev, fn && fn.name || '<anon>']); return this; },
          once(ev, fn) { socket.events.push(['req.once', ev, fn && fn.name || '<anon>']); return this; },
          resume() { socket.events.push(['req.resume']); return this; },
          pause() { socket.events.push(['req.pause']); return this; },
        };
        const beforeNet = netEventLog.length;
        let retKind = null;
        let error = null;
        try {
          const ret = handlers[hi](req, socket, Buffer.from(spec.head || '', 'latin1'));
          retKind = ret && typeof ret.then === 'function' ? 'promise' : typeof ret;
          if (ret && typeof ret.then === 'function') await ret.catch((e) => { error = e && (e.stack || e.message) || String(e); });
        } catch (e) {
          error = e && (e.stack || e.message) || String(e);
        }
        await new Promise((resolve) => setTimeout(resolve, 5));
        upgradeRuns.push({
          serverIndex: si,
          handlerIndex: hi,
          spec: { label: spec.label, url: spec.url, headers: spec.headers, headLen: (spec.head || '').length },
          retKind,
          error,
          socketEvents: socket.events,
          netEvents: netEventLog.slice(beforeNet),
        });
      }
    }
  }
"""


def make_generated() -> None:
    src = BASE.read_text()
    src = src.replace("const attempt = __dirname;", "const attempt = path.resolve(__dirname, '../../attempt-codex-04');\nconst probeAttempt = __dirname;")
    src = src.replace("const outDir = path.join(attempt, 'v8_server_real_deps_harness');", "const outDir = probeAttempt;")
    marker = "let capturedApp = null;\n"
    if marker not in src:
        raise RuntimeError("prelude marker not found")
    src = src.replace(marker, marker + PRELUDE + "\n", 1)
    if STUB_OLD not in src:
        raise RuntimeError("server stub marker not found")
    src = src.replace(STUB_OLD, STUB_NEW, 1)
    load_marker = "  const auth = loadAny('/snapshot/chal/src/auth.js');"
    if load_marker not in src:
        raise RuntimeError("load marker not found")
    src = src.replace(load_marker, UPGRADE_INSERT + "\n" + load_marker, 1)
    report_marker = "  const report = { loadError, routeSummary,"
    if report_marker not in src:
        raise RuntimeError("report marker not found")
    src = src.replace(
        report_marker,
        "  const report = { loadError, routeSummary, serverEventLog, netEventLog, upgradeRuns, capturedServers: capturedServers.map((s) => ({ kind: s.kind, createArgs: s.createArgs, handlers: Object.fromEntries(Object.entries(s.handlers).map(([k, v]) => [k, v.map((fn) => ({ name: fn && (fn.name || '<anon>'), length: fn && fn.length, sourceHead: String(fn).slice(0, 220) }))])) })),",
        1,
    )
    OUT.mkdir(parents=True, exist_ok=True)
    GENERATED.write_text(src)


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
            str(gen_in_work),
        ],
        cwd=str(CHAL),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=120,
    )
    (OUT / "stdout.txt").write_text(proc.stdout)
    (OUT / "stderr.txt").write_text(proc.stderr)
    report_path = OUT / "report.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else {}
    summary = {
        "returncode": proc.returncode,
        "stderr_tail": proc.stderr[-2000:],
        "loadError": report.get("loadError"),
        "routeSummary": report.get("routeSummary"),
        "serverEventLog": report.get("serverEventLog"),
        "netEventLog": report.get("netEventLog"),
        "capturedServers": report.get("capturedServers"),
        "upgradeRuns": report.get("upgradeRuns"),
        "flag_or_sink_terms": {
            term: (proc.stdout + proc.stderr + json.dumps(report)).lower().count(term)
            for term in ["readflag", "flag.txt", "child_process", "exec", "spawn", "net.connect", "createconnection", "ws_socket_path", "/tmp/whcms/whws.sock"]
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
