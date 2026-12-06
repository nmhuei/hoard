#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path


HOST_CHAL = Path(__file__).resolve().parents[2]
ATTEMPT_REL = Path("solve/attempt-codex-10")
OUT_REL = ATTEMPT_REL / "realtime_deobfuscation_probe"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")


HARNESS = r"""
const fs = require('fs');
const vm = require('vm');
const srcPath = process.argv[2];
const outPath = process.argv[3];
let src = fs.readFileSync(srcPath, 'utf8');

const marker = '(function(_0x1e53b4';
const pos = src.indexOf(marker);
if (pos < 0) throw new Error('rotation IIFE marker not found');
const hook = `
;const __decoded = [];
const __orig_a0_0x54f3 = a0_0x54f3;
a0_0x54f3 = function(i, k) {
  const v = __orig_a0_0x54f3(i, k);
  try { __decoded.push({i, k, v}); } catch (_) {}
  return v;
};
`;
src = src.slice(0, pos) + hook + src.slice(pos);

const eventLog = [];
function record(op, data) {
  eventLog.push({op, data});
}
function makeElement(name) {
  const listeners = {};
  return {
    name,
    dataset: {
      realtime: '1',
      token: 'probe-token',
      wsToken: 'probe-token',
      authToken: 'probe-token',
      username: 'reader',
      channel: 'main'
    },
    value: 'probe-message',
    textContent: '',
    innerHTML: '',
    className: '',
    disabled: false,
    style: {},
    children: [],
    classList: {
      add: (...xs) => record('classList.add', {name, xs}),
      remove: (...xs) => record('classList.remove', {name, xs}),
      toggle: (...xs) => record('classList.toggle', {name, xs})
    },
    appendChild: (child) => { record('appendChild', {name, child: child && child.name || child && child.textContent || typeof child}); return child; },
    prepend: (child) => { record('prepend', {name, child: child && child.name || child && child.textContent || typeof child}); return child; },
    remove: () => record('remove', {name}),
    setAttribute: (k, v) => record('setAttribute', {name, k, v}),
    getAttribute: (k) => {
      record('getAttribute', {name, k});
      if (k === 'data-token' || k === 'data-ws-token' || k === 'data-auth-token') return 'probe-token';
      return null;
    },
    addEventListener: (ev, fn) => {
      record('element.addEventListener', {name, ev, fn: fn && fn.name || '<anon>'});
      listeners[ev] = listeners[ev] || [];
      listeners[ev].push(fn);
    },
    dispatchEvent: (ev) => {
      const nameEv = typeof ev === 'string' ? ev : ev && ev.type;
      for (const fn of listeners[nameEv] || []) fn({type: nameEv, preventDefault(){ record('preventDefault', {name, ev: nameEv}); }});
    },
    querySelector: (sel) => { record('element.querySelector', {name, sel}); return makeElement(name + ' ' + sel); },
    querySelectorAll: (sel) => { record('element.querySelectorAll', {name, sel}); return [makeElement(name + ' ' + sel + '[0]')]; },
    focus: () => record('focus', {name}),
    scrollTo: (...args) => record('scrollTo', {name, args})
  };
}

const elements = new Map();
function getElement(sel) {
  if (!elements.has(sel)) elements.set(sel, makeElement(sel));
  return elements.get(sel);
}

class FakeWebSocket {
  constructor(url, protocols) {
    this.url = url;
    this.protocols = protocols;
    this.readyState = 1;
    this.listeners = {};
    FakeWebSocket.instances.push(this);
    record('WebSocket.new', {url, protocols});
  }
  addEventListener(ev, fn) {
    record('WebSocket.addEventListener', {url: this.url, ev, fn: fn && fn.name || '<anon>'});
    this.listeners[ev] = this.listeners[ev] || [];
    this.listeners[ev].push(fn);
  }
  send(data) {
    record('WebSocket.send', {url: this.url, data});
  }
  close() {
    record('WebSocket.close', {url: this.url});
  }
  emit(ev, payload) {
    for (const fn of this.listeners[ev] || []) {
      try { fn(payload || {type: ev}); } catch (e) { record('WebSocket.listener.error', {ev, error: String(e && e.stack || e)}); }
    }
  }
}
FakeWebSocket.instances = [];

const timers = [];
const context = {
  console: {
    log: (...xs) => record('console.log', xs.map(String)),
    error: (...xs) => record('console.error', xs.map(String)),
    warn: (...xs) => record('console.warn', xs.map(String))
  },
  setTimeout: (fn, ms) => { record('setTimeout', {fn: fn && fn.name || '<anon>', ms}); timers.push({fn, ms}); return timers.length; },
  clearTimeout: (id) => record('clearTimeout', {id}),
  setInterval: (fn, ms) => { record('setInterval', {fn: fn && fn.name || '<anon>', ms}); timers.push({fn, ms, interval: true}); return timers.length; },
  clearInterval: (id) => record('clearInterval', {id}),
  location: {protocol: 'http:', host: 'localhost:3000', pathname: '/dashboard', search: ''},
  window: null,
  document: null,
  WebSocket: FakeWebSocket,
  JSON,
  Boolean,
  String,
  Number,
  Array,
  Date,
  Math,
  URL,
  URLSearchParams
};
context.window = context;
context.document = {
  readyState: 'complete',
  body: getElement('body'),
  documentElement: getElement('html'),
  querySelector: (sel) => { record('document.querySelector', {sel}); return getElement(sel); },
  querySelectorAll: (sel) => { record('document.querySelectorAll', {sel}); return [getElement(sel + '[0]'), getElement(sel + '[1]')]; },
  getElementById: (id) => { record('document.getElementById', {id}); return getElement('#' + id); },
  createElement: (tag) => { record('document.createElement', {tag}); return makeElement('<' + tag + '>'); },
  createTextNode: (text) => ({name: '#text', textContent: String(text)}),
  addEventListener: (ev, fn) => {
    record('document.addEventListener', {ev, fn: fn && fn.name || '<anon>'});
    if (ev === 'DOMContentLoaded') {
      try { fn({type: ev}); } catch (e) { record('document.listener.error', {ev, error: String(e && e.stack || e)}); }
    }
  }
};

let loadError = null;
try {
  vm.runInNewContext(src, context, {filename: 'realtime.js', timeout: 3000});
} catch (e) {
  loadError = String(e && e.stack || e);
}

for (const ws of FakeWebSocket.instances) {
  ws.emit('open', {type: 'open'});
  for (const payload of [
    {type: 'ready'},
    {type: 'auth', ok: true},
    {type: 'auth', ok: false},
    {type: 'message', from: 'server', text: 'hello'},
    {type: 'process', ok: true, folder: 'folder42', count: 7},
    {type: 'process', ok: false},
    {type: 'error', message: 'err-probe'}
  ]) {
    ws.emit('message', {type: 'message', data: JSON.stringify(payload)});
  }
  ws.emit('close', {type: 'close'});
  ws.emit('error', {type: 'error'});
}

for (const [idx, timer] of timers.slice(0, 4).entries()) {
  try { if (typeof timer.fn === 'function') timer.fn(); } catch (e) { record('timer.error', {idx, error: String(e && e.stack || e)}); }
}

const decoded = context.__decoded || [];
const uniqueDecoded = [...new Set(decoded.map(x => String(x.v)))].sort();
const suspiciousTerms = ['flag', 'NHNC', 'read', 'admin', 'process', 'debug', 'token', 'secret', 'ws', 'socket', 'eval', 'Function', 'constructor', 'fetch', 'http', 'file', 'upload', 'cmd', 'shell'];
const suspiciousDecoded = uniqueDecoded.filter(s => suspiciousTerms.some(t => s.toLowerCase().includes(t.toLowerCase())));
const report = {
  loadError,
  decodedCount: decoded.length,
  uniqueDecodedCount: uniqueDecoded.length,
  suspiciousDecoded,
  decodedSample: uniqueDecoded.slice(0, 300),
  eventLog,
  wsInstances: FakeWebSocket.instances.map(ws => ({url: ws.url, protocols: ws.protocols})),
  wsSends: eventLog.filter(e => e.op === 'WebSocket.send').map(e => e.data),
  selectors: eventLog.filter(e => e.op.endsWith('querySelector') || e.op.endsWith('querySelectorAll') || e.op === 'document.getElementById').map(e => e.data),
  decoded: decoded.slice(0, 2000)
};
fs.writeFileSync(outPath, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({
  loadError,
  decodedCount: report.decodedCount,
  uniqueDecodedCount: report.uniqueDecodedCount,
  suspiciousDecoded,
  wsInstances: report.wsInstances,
  wsSends: report.wsSends,
  selectors: report.selectors.slice(0, 50),
  eventCount: eventLog.length
}, null, 2));
"""


def run_outer() -> int:
    out = HOST_CHAL / OUT_REL
    out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(HOST_CHAL / "handout/dist.zip") as zf:
        js = zf.read("dist/public/assets/realtime.js")
    (out / "realtime.js").write_bytes(js)
    (out / "harness.js").write_text(HARNESS)
    cmd = [
        str(BOX),
        str(HOST_CHAL),
        "node",
        str(Path("/work") / OUT_REL / "harness.js"),
        str(Path("/work") / OUT_REL / "realtime.js"),
        str(Path("/work") / OUT_REL / "report.json"),
    ]
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    (out / "stdout.txt").write_text(proc.stdout)
    (out / "stderr.txt").write_text(proc.stderr)
    report_path = out / "report.json"
    if report_path.exists():
        report = json.loads(report_path.read_text())
    else:
        report = {"missing_report": True}
    summary = {
        "returncode": proc.returncode,
        "loadError": report.get("loadError"),
        "decodedCount": report.get("decodedCount"),
        "uniqueDecodedCount": report.get("uniqueDecodedCount"),
        "suspiciousDecoded": report.get("suspiciousDecoded", []),
        "wsInstances": report.get("wsInstances", []),
        "wsSends": report.get("wsSends", []),
        "selectors": report.get("selectors", [])[:80],
        "stdout_tail": proc.stdout[-2000:],
        "stderr_tail": proc.stderr[-2000:],
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if proc.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(run_outer())
