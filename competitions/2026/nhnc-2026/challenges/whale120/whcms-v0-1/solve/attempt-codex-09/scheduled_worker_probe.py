#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
BASE = CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness.js"
OUT = ATTEMPT / "scheduled_worker_probe"
GENERATED = OUT / "generated_worker_harness.js"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


PRELUDE = r"""
const timerLog = [];
const scheduledTasks = [];
const childProcessLog = [];
const workerThreadLog = [];
const processEventLog = [];

const realSetTimeout = global.setTimeout;
const realSetInterval = global.setInterval;
const realClearTimeout = global.clearTimeout;
const realClearInterval = global.clearInterval;

function safeBrief(v) {
  if (typeof v === 'function') return `[fn ${v.name || '<anon>'}]`;
  if (Buffer.isBuffer(v)) return `[Buffer ${v.length} ${v.toString('latin1', 0, Math.min(v.length, 120))}]`;
  if (v && typeof v === 'object') {
    const out = {};
    for (const k of Object.keys(v).slice(0, 20)) {
      const val = v[k];
      if (typeof val === 'function') out[k] = `[fn ${val.name || '<anon>'}]`;
      else if (Buffer.isBuffer(val)) out[k] = `[Buffer ${val.length}]`;
      else if (val && typeof val === 'object') out[k] = '[object]';
      else out[k] = val;
    }
    return out;
  }
  return v === undefined ? '[undefined]' : String(v);
}

function captureTimer(kind, fn, delay, args) {
  const entry = {
    id: scheduledTasks.length + 1,
    kind,
    delay: delay === undefined ? null : Number(delay),
    fnName: fn && (fn.name || '<anon>'),
    fnArity: fn && fn.length,
    args: Array.from(args || []).map(safeBrief),
    sourceHead: typeof fn === 'function' ? String(fn).slice(0, 500) : safeBrief(fn),
  };
  timerLog.push({ op: kind, entry });
  if (typeof fn === 'function') scheduledTasks.push({ ...entry, fn, rawArgs: Array.from(args || []) });
  return { __fakeTimer: true, id: entry.id, kind };
}

function installTimerCapture() {
  global.setTimeout = (fn, delay, ...args) => captureTimer('setTimeout', fn, delay, args);
  global.setInterval = (fn, delay, ...args) => captureTimer('setInterval', fn, delay, args);
  global.clearTimeout = (id) => { timerLog.push({ op: 'clearTimeout', id: safeBrief(id) }); };
  global.clearInterval = (id) => { timerLog.push({ op: 'clearInterval', id: safeBrief(id) }); };
}

function restoreTimers() {
  global.setTimeout = realSetTimeout;
  global.setInterval = realSetInterval;
  global.clearTimeout = realClearTimeout;
  global.clearInterval = realClearInterval;
}

installTimerCapture();

const realProcessOn = process.on.bind(process);
process.on = function(ev, fn) {
  processEventLog.push({ op: 'process.on', ev: String(ev), fn: fn && (fn.name || '<anon>'), sourceHead: typeof fn === 'function' ? String(fn).slice(0, 220) : safeBrief(fn) });
  return realProcessOn(ev, fn);
};

function fakeProc(kind) {
  return {
    kind,
    pid: 4242,
    stdout: { on() { return this; }, once() { return this; }, pipe() { return this; }, setEncoding() { return this; } },
    stderr: { on() { return this; }, once() { return this; }, pipe() { return this; }, setEncoding() { return this; } },
    stdin: { write() { return true; }, end() {}, on() { return this; } },
    on(ev, fn) {
      childProcessLog.push({ op: `${kind}.on`, ev: String(ev), fn: fn && (fn.name || '<anon>') });
      if (ev === 'close' || ev === 'exit') process.nextTick(() => fn && fn(0, null));
      return this;
    },
    once(ev, fn) { return this.on(ev, fn); },
    kill(sig) { childProcessLog.push({ op: `${kind}.kill`, sig: sig || null }); return true; },
  };
}

const childProcessStub = {
  exec(cmd, opts, cb) {
    if (typeof opts === 'function') { cb = opts; opts = undefined; }
    childProcessLog.push({ op: 'exec', cmd: String(cmd), opts: safeBrief(opts) });
    if (cb) process.nextTick(() => cb(null, '', ''));
    return fakeProc('exec');
  },
  execSync(cmd, opts) {
    childProcessLog.push({ op: 'execSync', cmd: String(cmd), opts: safeBrief(opts) });
    return Buffer.from('');
  },
  execFile(file, args, opts, cb) {
    if (typeof args === 'function') { cb = args; args = []; opts = undefined; }
    else if (typeof opts === 'function') { cb = opts; opts = undefined; }
    childProcessLog.push({ op: 'execFile', file: String(file), args: Array.isArray(args) ? args.map(String) : safeBrief(args), opts: safeBrief(opts) });
    if (cb) process.nextTick(() => cb(null, '', ''));
    return fakeProc('execFile');
  },
  execFileSync(file, args, opts) {
    childProcessLog.push({ op: 'execFileSync', file: String(file), args: Array.isArray(args) ? args.map(String) : safeBrief(args), opts: safeBrief(opts) });
    return Buffer.from('');
  },
  spawn(file, args, opts) {
    childProcessLog.push({ op: 'spawn', file: String(file), args: Array.isArray(args) ? args.map(String) : safeBrief(args), opts: safeBrief(opts) });
    return fakeProc('spawn');
  },
  spawnSync(file, args, opts) {
    childProcessLog.push({ op: 'spawnSync', file: String(file), args: Array.isArray(args) ? args.map(String) : safeBrief(args), opts: safeBrief(opts) });
    return { status: 0, stdout: Buffer.from(''), stderr: Buffer.from('') };
  },
  fork(file, args, opts) {
    childProcessLog.push({ op: 'fork', file: String(file), args: Array.isArray(args) ? args.map(String) : safeBrief(args), opts: safeBrief(opts) });
    return fakeProc('fork');
  },
};

const timersStub = {
  setTimeout: (...args) => global.setTimeout(...args),
  setInterval: (...args) => global.setInterval(...args),
  clearTimeout: (...args) => global.clearTimeout(...args),
  clearInterval: (...args) => global.clearInterval(...args),
  setImmediate: (...args) => {
    timerLog.push({ op: 'setImmediate', fn: args[0] && (args[0].name || '<anon>'), sourceHead: typeof args[0] === 'function' ? String(args[0]).slice(0, 260) : safeBrief(args[0]) });
    return captureTimer('setImmediate', args[0], 0, args.slice(1));
  },
  clearImmediate: (id) => { timerLog.push({ op: 'clearImmediate', id: safeBrief(id) }); },
};

const workerThreadsStub = {
  isMainThread: true,
  parentPort: null,
  workerData: null,
  Worker: class FakeWorker {
    constructor(filename, options) {
      this.filename = filename;
      this.options = options;
      workerThreadLog.push({ op: 'new Worker', filename: String(filename), options: safeBrief(options) });
    }
    on(ev, fn) { workerThreadLog.push({ op: 'Worker.on', ev: String(ev), fn: fn && (fn.name || '<anon>') }); return this; }
    once(ev, fn) { return this.on(ev, fn); }
    postMessage(msg) { workerThreadLog.push({ op: 'Worker.postMessage', msg: safeBrief(msg) }); }
    terminate() { workerThreadLog.push({ op: 'Worker.terminate' }); return Promise.resolve(0); }
  }
};

async function runScheduledOnce(limit = 12) {
  const scheduledRuns = [];
  const toRun = scheduledTasks.slice(0, limit);
  for (const task of toRun) {
    installTimerCapture();
    const before = {
      timerLog: timerLog.length,
      childProcessLog: childProcessLog.length,
      fsLog: fsLog.length,
      dbLog: dbLog.length,
      fetchLog: fetchLog.length,
      workerThreadLog: workerThreadLog.length,
    };
    let retKind = null;
    let error = null;
    try {
      const ret = task.fn(...task.rawArgs);
      retKind = ret && typeof ret.then === 'function' ? 'promise' : typeof ret;
      if (ret && typeof ret.then === 'function') await ret.catch((e) => { error = e && (e.stack || e.message) || String(e); });
    } catch (e) {
      error = e && (e.stack || e.message) || String(e);
    }
    restoreTimers();
    await new Promise((resolve) => realSetTimeout(resolve, 5));
    scheduledRuns.push({
      id: task.id,
      kind: task.kind,
      delay: task.delay,
      fnName: task.fnName,
      retKind,
      error,
      newTimerLog: timerLog.slice(before.timerLog),
      newChildProcessLog: childProcessLog.slice(before.childProcessLog),
      newFsLog: fsLog.slice(before.fsLog),
      newDbLog: dbLog.slice(before.dbLog),
      newFetchLog: fetchLog.slice(before.fetchLog),
      newWorkerThreadLog: workerThreadLog.slice(before.workerThreadLog),
    });
  }
  restoreTimers();
  return scheduledRuns;
}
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
    marker = "let capturedApp = null;\n"
    if marker not in src:
        raise RuntimeError("prelude marker not found")
    src = src.replace(marker, marker + PRELUDE + "\n", 1)
    require_marker = "  if (resolved === 'net') return netStub;\n"
    if require_marker not in src:
        raise RuntimeError("require marker not found")
    src = src.replace(
        require_marker,
        require_marker
        + "  if (resolved === 'child_process' || resolved === 'node:child_process') return childProcessStub;\n"
        + "  if (resolved === 'timers' || resolved === 'node:timers') return timersStub;\n"
        + "  if (resolved === 'worker_threads' || resolved === 'node:worker_threads') return workerThreadsStub;\n",
        1,
    )
    core_marker = "if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved))"
    if core_marker in src:
        src = src.replace(core_marker, "if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder', 'node:stream', 'node:events'].includes(resolved))", 1)
    load_line = "  try { loadAny('/snapshot/chal/src/server.js'); } catch (e) { loadError = e && (e.stack || e.message) || String(e); }"
    if load_line not in src:
        raise RuntimeError("server load line not found")
    src = src.replace(
        load_line,
        load_line
        + "\n  restoreTimers();\n  const loadScheduledTasks = scheduledTasks.map((t) => ({ id: t.id, kind: t.kind, delay: t.delay, fnName: t.fnName, fnArity: t.fnArity, args: t.args, sourceHead: t.sourceHead }));\n  const scheduledRuns = await runScheduledOnce(20);",
        1,
    )
    report_line = "  const report = { loadError, routeSummary, routeLog: routeLog.map((r) => ({ method: r.method, args: r.args })), appLog, runs, appRuns, uploadMatrix, uploadTraversalMatrix, loginMatrix, dbLog, fsLog, fetchLog, requireLog: requireLog.slice(0, 400) };"
    if report_line not in src:
        raise RuntimeError("report line not found")
    src = src.replace(
        report_line,
        "  const report = { loadError, routeSummary, loadScheduledTasks, scheduledRuns, timerLog, childProcessLog, workerThreadLog, processEventLog, routeLog: routeLog.map((r) => ({ method: r.method, args: r.args })), appLog, runs, appRuns, uploadMatrix, uploadTraversalMatrix, loginMatrix, dbLog, fsLog, fetchLog, requireLog: requireLog.slice(0, 500) };",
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
    corpus = (proc.stdout + proc.stderr + json.dumps(report, sort_keys=True)).lower()
    scheduled_runs = report.get("scheduledRuns") or []
    summary = {
        "returncode": proc.returncode,
        "stderr_tail": proc.stderr[-2500:],
        "loadError": report.get("loadError"),
        "routeSummary": report.get("routeSummary"),
        "loadScheduledTasks": report.get("loadScheduledTasks"),
        "scheduledRuns": [
            {
                "id": r.get("id"),
                "kind": r.get("kind"),
                "delay": r.get("delay"),
                "fnName": r.get("fnName"),
                "error": r.get("error"),
                "newChildProcessLog": r.get("newChildProcessLog"),
                "newWorkerThreadLog": r.get("newWorkerThreadLog"),
                "newFsLog": r.get("newFsLog"),
                "newDbLog": r.get("newDbLog"),
                "newFetchLog": r.get("newFetchLog"),
            }
            for r in scheduled_runs
        ],
        "childProcessLog": report.get("childProcessLog"),
        "workerThreadLog": report.get("workerThreadLog"),
        "processEventLog": report.get("processEventLog"),
        "term_hits": {
            term: corpus.count(term)
            for term in [
                "readflag",
                "flag.txt",
                "child_process",
                "exec",
                "spawn",
                "worker",
                "setinterval",
                "settimeout",
                "ffmpeg",
                "sign-token",
                "whws",
            ]
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
