#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import textwrap
import zipfile
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "client_dom_flow_audit"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    return env


def extract_client_js() -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(CHAL / "handout" / "dist.zip") as zf:
        data = zf.read("dist/public/assets/realtime.js")
    dst = OUT / "realtime.js"
    dst.write_bytes(data)
    return dst


def write_harness() -> Path:
    harness = r"""
const fs = require('fs');
const path = require('path');

const outDir = __dirname;
const source = fs.readFileSync(path.join(outDir, 'realtime.js'), 'utf8');
const log = {
  selectors: [],
  queryAllSelectors: [],
  eventListeners: [],
  websocketUrls: [],
  websocketSends: [],
  console: [],
  timers: [],
  elementMutations: [],
  errors: [],
};

function note(kind, value) {
  log[kind].push(value);
}

function makeClassList(name) {
  return {
    add: (...xs) => note('elementMutations', {name, op: 'class.add', xs}),
    remove: (...xs) => note('elementMutations', {name, op: 'class.remove', xs}),
    toggle: (...xs) => note('elementMutations', {name, op: 'class.toggle', xs}),
    contains: () => false,
  };
}

const elements = new Map();
const handlers = [];

function makeElement(name) {
  if (elements.has(name)) return elements.get(name);
  const dataset = new Proxy({
    token: 'FAKE.READER.MEMBER.TOKEN',
    realtime: 'enabled',
    ws: '/ws',
    username: 'reader',
    role: 'member',
    process: 'POST_ROW_POISON_PROCESS',
    folder: 'POST_ROW_POISON_PROCESS',
  }, {
    get(obj, prop) {
      const key = String(prop);
      note('elementMutations', {name, op: 'dataset.get', key});
      if (key in obj) return obj[key];
      if (/token/i.test(key)) return 'FAKE.READER.MEMBER.TOKEN';
      if (/ws|socket|url/i.test(key)) return '/ws';
      if (/user/i.test(key)) return 'reader';
      if (/role/i.test(key)) return 'member';
      if (/process|folder|name/i.test(key)) return 'POST_ROW_POISON_PROCESS';
      return 'enabled';
    }
  });
  const el = {
    name,
    value: name.includes('process') || name.includes('folder') || name.includes('name') ? 'POST_ROW_POISON_PROCESS' : 'FAKE.READER.MEMBER.TOKEN',
    textContent: name.includes('process') || name.includes('folder') || name.includes('name') ? 'POST_ROW_POISON_PROCESS' : 'FAKE.READER.MEMBER.TOKEN',
    innerHTML: '',
    disabled: false,
    dataset,
    style: {},
    classList: makeClassList(name),
    appendChild: (child) => note('elementMutations', {name, op: 'appendChild', child: child && child.name || child && child.textContent || String(child)}),
    prepend: (child) => note('elementMutations', {name, op: 'prepend', child: child && child.name || child && child.textContent || String(child)}),
    remove: () => note('elementMutations', {name, op: 'remove'}),
    setAttribute: (k, v) => note('elementMutations', {name, op: 'setAttribute', k, v}),
    getAttribute: (k) => {
      if (k === 'data-token' || k === 'data-realtime-token' || k === 'data-realtime') return 'FAKE.READER.MEMBER.TOKEN';
      if (k === 'data-ws' || k === 'data-socket') return '/ws';
      if (k === 'data-username') return 'reader';
      if (k === 'data-role') return 'member';
      return null;
    },
    addEventListener: (type, cb) => {
      note('eventListeners', {target: name, type});
      handlers.push({target: name, type, cb});
    },
    querySelector: (sel) => {
      note('selectors', `${name} ${sel}`);
      return makeElement(`${name} ${sel}`);
    },
    querySelectorAll: (sel) => {
      note('queryAllSelectors', `${name} ${sel}`);
      return [];
    },
    focus: () => note('elementMutations', {name, op: 'focus'}),
    reset: () => note('elementMutations', {name, op: 'reset'}),
    matches: () => false,
    closest: (sel) => {
      note('selectors', `${name} closest ${sel}`);
      return makeElement(`${name} closest ${sel}`);
    },
  };
  const proxied = new Proxy(el, {
    get(obj, prop) {
      const key = String(prop);
      if (!['classList', 'dataset', 'style'].includes(key)) note('elementMutations', {name, op: 'prop.get', key});
      if (key in obj) return obj[key];
      if (/token/i.test(key)) return 'FAKE.READER.MEMBER.TOKEN';
      if (/value|text|html/i.test(key)) return 'FAKE.READER.MEMBER.TOKEN';
      if (/disabled|checked/i.test(key)) return false;
      return undefined;
    },
    set(obj, prop, value) {
      note('elementMutations', {name, op: 'prop.set', key: String(prop), value: String(value)});
      obj[prop] = value;
      return true;
    }
  });
  elements.set(name, proxied);
  return proxied;
}

global.console = {
  log: (...args) => note('console', {level: 'log', args: args.map(String)}),
  warn: (...args) => note('console', {level: 'warn', args: args.map(String)}),
  error: (...args) => note('console', {level: 'error', args: args.map(String)}),
};

global.window = {
  location: {protocol: 'http:', host: '127.0.0.1:3000', pathname: '/dashboard'},
  setTimeout: (cb, ms) => { note('timers', {kind: 'setTimeout', ms}); return 1; },
  clearTimeout: () => {},
  addEventListener: (type, cb) => {
    note('eventListeners', {target: 'window', type});
    handlers.push({target: 'window', type, cb});
  },
};
global.location = global.window.location;
global.navigator = {userAgent: 'codex-client-flow-audit'};
global.setTimeout = global.window.setTimeout;
global.clearTimeout = global.window.clearTimeout;

global.document = {
  readyState: 'complete',
  body: makeElement('body'),
  addEventListener: (type, cb) => {
    note('eventListeners', {target: 'document', type});
    handlers.push({target: 'document', type, cb});
    if (type === 'DOMContentLoaded') cb();
  },
  createElement: (tag) => makeElement(`create:${tag}`),
  createTextNode: (text) => ({name: `text:${text}`, textContent: text}),
  querySelector: (sel) => {
    note('selectors', sel);
    return makeElement(sel);
  },
  querySelectorAll: (sel) => {
    note('queryAllSelectors', sel);
    if (/post|row|note|table|tbody|tr|td/i.test(sel)) {
      return [makeElement(`${sel}:poison-row`)];
    }
    return [];
  },
  getElementById: (id) => {
    note('selectors', `#${id}`);
    return makeElement(`#${id}`);
  },
};

class FakeWebSocket {
  constructor(url) {
    this.url = url;
    this.readyState = 1;
    this.listeners = {};
    note('websocketUrls', url);
    FakeWebSocket.instances.push(this);
  }
  addEventListener(type, cb) {
    note('eventListeners', {target: 'WebSocket', type});
    this.listeners[type] = this.listeners[type] || [];
    this.listeners[type].push(cb);
  }
  send(data) {
    let parsed = null;
    try { parsed = JSON.parse(data); } catch (_) {}
    note('websocketSends', {raw: data, parsed});
  }
  close() {
    this.readyState = 3;
  }
  emit(type, data) {
    for (const cb of this.listeners[type] || []) cb(data);
  }
}
FakeWebSocket.instances = [];
global.WebSocket = FakeWebSocket;

try {
  eval(source);
  for (const ws of FakeWebSocket.instances) {
    ws.emit('open', {});
    ws.emit('message', {data: JSON.stringify({type: 'auth', ok: true})});
    ws.emit('message', {data: JSON.stringify({type: 'message', from: 'reader', text: 'server echo'})});
    ws.emit('message', {data: JSON.stringify({type: 'process', ok: true, folder: '1', count: 2})});
  }
  for (const h of [...handlers]) {
    if (h.type === 'submit' || h.type === 'click') {
      try {
        h.cb({preventDefault: () => note('elementMutations', {name: h.target, op: 'preventDefault'})});
      } catch (err) {
        note('errors', {where: `${h.target}:${h.type}`, message: err && err.stack || String(err)});
      }
    }
  }
} catch (err) {
  note('errors', {where: 'eval', message: err && err.stack || String(err)});
}

const interestingSelectors = log.selectors.concat(log.queryAllSelectors).filter(s => /post|row|note|table|tbody|tr|td|process|message|token|realtime|upload|folder|name/i.test(s));
const summary = {
  selectorCount: log.selectors.length,
  queryAllCount: log.queryAllSelectors.length,
  interestingSelectors,
  eventListeners: log.eventListeners,
  websocketUrls: log.websocketUrls,
  websocketSends: log.websocketSends,
  errors: log.errors,
  postDomSelectors: interestingSelectors.filter(s => /post|row|note|table|tbody|tr|td/i.test(s)),
  processFrames: log.websocketSends.filter(x => x.parsed && x.parsed.type === 'process'),
  messageFrames: log.websocketSends.filter(x => x.parsed && x.parsed.type === 'message'),
};
fs.writeFileSync(path.join(outDir, 'client_dom_report.json'), JSON.stringify(log, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
"""
    path = OUT / "generated_client_harness.js"
    path.write_text(textwrap.dedent(harness).lstrip())
    return path


def main() -> int:
    extract_client_js()
    harness = write_harness()
    env = docker_env()
    harness_in_work = Path("/work") / harness.relative_to(CHAL)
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
            str(harness_in_work),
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
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else {"missing_summary": True}
    summary["returncode"] = proc.returncode
    summary["stderr_tail"] = proc.stderr[-2000:]
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if proc.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
