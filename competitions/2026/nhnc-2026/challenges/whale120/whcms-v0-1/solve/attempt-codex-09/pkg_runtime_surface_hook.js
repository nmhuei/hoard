const fs = require("fs");
const path = require("path");
const Module = require("module");

const logPath = process.env.CODEX09_TRACE_LOG || "/tmp/codex09-trace.jsonl";
const label = process.env.CODEX09_TRACE_LABEL || "process";

function safeArg(value) {
  if (typeof value === "function") return `[function ${value.name || "anonymous"}]`;
  if (typeof value === "string") return value.length > 500 ? value.slice(0, 500) + "...<trimmed>" : value;
  if (Buffer.isBuffer(value)) return `[buffer ${value.length}]`;
  if (value && typeof value === "object") {
    if (value.href) return String(value.href);
    if (value.path || value.pathname || value.hostname || value.host) {
      return {
        method: value.method,
        protocol: value.protocol,
        host: value.host || value.hostname,
        port: value.port,
        path: value.path || value.pathname,
      };
    }
    try {
      return JSON.parse(JSON.stringify(value));
    } catch {
      return Object.prototype.toString.call(value);
    }
  }
  return value;
}

function log(event, fields) {
  const row = {
    ts: Date.now(),
    label,
    pid: process.pid,
    event,
    ...fields,
  };
  try {
    fs.appendFileSync(logPath, JSON.stringify(row) + "\n");
  } catch {}
}

function wrapMethod(obj, name, event) {
  if (!obj || typeof obj[name] !== "function" || obj[name].__codex09Wrapped) return;
  const orig = obj[name];
  function wrapped(...args) {
    log(event || name, { args: args.map(safeArg), stack: new Error().stack.split("\n").slice(2, 7) });
    return orig.apply(this, args);
  }
  wrapped.__codex09Wrapped = true;
  obj[name] = wrapped;
}

function patchFs() {
  for (const name of [
    "open",
    "openSync",
    "readFile",
    "readFileSync",
    "createReadStream",
    "readdir",
    "readdirSync",
    "stat",
    "statSync",
    "lstat",
    "lstatSync",
    "existsSync",
  ]) {
    wrapMethod(fs, name, `fs.${name}`);
  }
}

function patchChildProcess() {
  try {
    const cp = require("child_process");
    for (const name of ["exec", "execFile", "execSync", "execFileSync", "spawn", "spawnSync"]) {
      wrapMethod(cp, name, `child_process.${name}`);
    }
  } catch (err) {
    log("patchChildProcess.error", { error: String(err) });
  }
}

function patchNetwork() {
  for (const modName of ["http", "https"]) {
    try {
      const mod = require(modName);
      wrapMethod(mod, "request", `${modName}.request`);
      wrapMethod(mod, "get", `${modName}.get`);
    } catch {}
  }
  try {
    const net = require("net");
    wrapMethod(net.Socket.prototype, "connect", "net.Socket.connect");
  } catch {}
  if (typeof global.fetch === "function" && !global.fetch.__codex09Wrapped) {
    const orig = global.fetch;
    global.fetch = function wrappedFetch(...args) {
      log("global.fetch", { args: args.map(safeArg), stack: new Error().stack.split("\n").slice(2, 7) });
      return orig.apply(this, args);
    };
    global.fetch.__codex09Wrapped = true;
  }
}

function summarizeExpressLayer(layer) {
  const out = {};
  if (!layer || typeof layer !== "object") return out;
  if (layer.route) {
    out.routePath = safeArg(layer.route.path);
    out.methods = layer.route.methods;
    out.stackLen = Array.isArray(layer.route.stack) ? layer.route.stack.length : undefined;
  }
  if (layer.name) out.name = layer.name;
  if (layer.regexp) out.regexp = String(layer.regexp);
  if (layer.path) out.path = safeArg(layer.path);
  if (layer.keys) out.keys = safeArg(layer.keys);
  if (layer.handle && layer.handle.name) out.handleName = layer.handle.name;
  if (layer.handle && layer.handle._router && Array.isArray(layer.handle._router.stack)) {
    out.nested = layer.handle._router.stack.map(summarizeExpressLayer);
  }
  return out;
}

function dumpRequestListeners(server) {
  const listeners = [];
  try {
    const raw = server.listeners ? server.listeners("request") : [];
    for (const fn of raw) {
      const row = {
        name: fn && fn.name,
        keys: fn && typeof fn === "function" ? Object.keys(fn).slice(0, 20) : [],
      };
      if (fn && fn._router && Array.isArray(fn._router.stack)) {
        row.routerStack = fn._router.stack.map(summarizeExpressLayer);
      }
      listeners.push(row);
    }
  } catch (err) {
    listeners.push({ error: String(err) });
  }
  return listeners;
}

function patchHttpServer() {
  try {
    const http = require("http");
    wrapMethod(http.Server.prototype, "listen", "http.Server.listen");
    if (!http.Server.prototype.emit.__codex09Wrapped) {
      const origEmit = http.Server.prototype.emit;
      http.Server.prototype.emit = function wrappedEmit(event, ...args) {
        if (event === "request") {
          const req = args[0];
          log("http.incoming", {
            method: req && req.method,
            url: req && req.url,
            headers: req && req.headers,
          });
          if (!this.__codex09RequestStackDumped) {
            this.__codex09RequestStackDumped = true;
            log("http.request.listeners", { listeners: dumpRequestListeners(this) });
          }
        }
        return origEmit.call(this, event, ...args);
      };
      http.Server.prototype.emit.__codex09Wrapped = true;
    }
  } catch {}
}

function patchExpress(express) {
  if (!express || express.__codex09Patched) return express;
  express.__codex09Patched = true;

  const methods = ["use", "get", "post", "put", "patch", "delete", "options", "all"];
  function patchProto(proto, protoLabel) {
    for (const method of methods) {
      if (!proto || typeof proto[method] !== "function" || proto[method].__codex09Wrapped) continue;
      const orig = proto[method];
      function wrappedRoute(...args) {
        log("express.route", {
          proto: protoLabel,
          method,
          path: typeof args[0] === "string" || Array.isArray(args[0]) || args[0] instanceof RegExp ? safeArg(args[0]) : "(middleware)",
          args: args.map(safeArg),
          stack: new Error().stack.split("\n").slice(2, 8),
        });
        return orig.apply(this, args);
      }
      wrappedRoute.__codex09Wrapped = true;
      proto[method] = wrappedRoute;
    }
  }

  if (express.application) patchProto(express.application, "application");
  if (express.Router && express.Router.__proto__) patchProto(express.Router.__proto__, "Router.__proto__");
  const origRouter = express.Router;
  if (typeof origRouter === "function" && !origRouter.__codex09Wrapped) {
    express.Router = function wrappedRouter(...args) {
      log("express.Router", { args: args.map(safeArg), stack: new Error().stack.split("\n").slice(2, 8) });
      const router = origRouter.apply(this, args);
      patchProto(router, "router");
      return router;
    };
    try {
      Object.assign(express.Router, origRouter);
    } catch (err) {
      log("express.Router.assign.error", { error: String(err) });
    }
    express.Router.__codex09Wrapped = true;
  }

  if (typeof express.static === "function" && !express.static.__codex09Wrapped) {
    const origStatic = express.static;
    express.static = function wrappedStatic(root, options) {
      log("express.static", { root: safeArg(root), options: safeArg(options), stack: new Error().stack.split("\n").slice(2, 8) });
      return origStatic.apply(this, arguments);
    };
    express.static.__codex09Wrapped = true;
  }
  return express;
}

if (process.env.CODEX09_TRACE_FS === "1") patchFs();
patchChildProcess();
patchNetwork();
patchHttpServer();

const origLoad = Module._load;
Module._load = function patchedLoad(request, parent, isMain) {
  const exported = origLoad.apply(this, arguments);
  if (request === "express") {
    log("require.express", { parent: parent && parent.filename });
    return patchExpress(exported);
  }
  if (request === "child_process") patchChildProcess();
  if (request === "http" || request === "https" || request === "net") patchNetwork();
  return exported;
};

log("hook.loaded", { argv: process.argv, execPath: process.execPath, cwd: process.cwd() });
