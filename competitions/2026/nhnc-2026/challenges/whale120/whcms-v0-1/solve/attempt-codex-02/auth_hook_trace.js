const fs = require("fs");
const Module = require("module");
const crypto = require("crypto");
const http = require("http");

const LOG = process.env.WHCMS_HOOK_LOG || "/attempt/work/auth-hook-runtime/hook.log";

function safe(v, max = 1200) {
  try {
    if (v && typeof v === "object" && v.method && v.url && v.headers) {
      return JSON.stringify({
        req: true,
        method: v.method,
        url: v.url,
        headers: v.headers,
        cookies: v.cookies,
        user: v.user,
      }).slice(0, max);
    }
    if (v && typeof v === "object" && typeof v.status === "function" && typeof v.redirect === "function") {
      return JSON.stringify({ res: true, headersSent: v.headersSent, locals: v.locals }).slice(0, max);
    }
    if (typeof v === "function") return `[fn ${v.name}] ${Function.prototype.toString.call(v).slice(0, max)}`;
    if (Buffer.isBuffer(v)) return `Buffer(${v.length}):${v.toString("hex").slice(0, max)}`;
    if (typeof v === "string") return v.length > max ? v.slice(0, max) + "..." : v;
    const j = JSON.stringify(v);
    return j && j.length > max ? j.slice(0, max) + "..." : j;
  } catch (e) {
    return String(v);
  }
}

function log(...items) {
  try {
    fs.appendFileSync(LOG, items.map((x) => safe(x)).join(" ") + "\n");
  } catch (e) {}
}

log("HOOK_AUTH_TRACE loaded", process.argv.join(" "));

const origRandomBytes = crypto.randomBytes;
crypto.randomBytes = function patchedRandomBytes(n, cb) {
  const r = origRandomBytes.apply(this, arguments);
  if (Buffer.isBuffer(r)) log("CRYPTO.randomBytes", n, r.toString("hex"));
  return r;
};

if (typeof globalThis.fetch === "function") {
  const origFetch = globalThis.fetch;
  globalThis.fetch = function patchedFetch(url, opts) {
    log("FETCH", url, opts);
    return origFetch.apply(this, arguments).then((resp) => {
      log("FETCH_RET", resp.status, resp.url);
      return resp;
    });
  };
}

const origRequest = http.request;
http.request = function patchedRequest(options, cb) {
  log("HTTP_REQUEST", options);
  return origRequest.apply(this, arguments);
};

const origLoad = Module._load;

function wrapExports(exp, resolved) {
  if (!exp || (typeof exp !== "object" && typeof exp !== "function") || exp.__auth_trace_wrapped) return exp;
  Object.defineProperty(exp, "__auth_trace_wrapped", { value: true });
  const keys = typeof exp === "function" ? [] : Object.keys(exp);
  log("MODULE_EXPORTS", resolved, keys);
  for (const key of keys) {
    if (typeof exp[key] !== "function") continue;
    log("FN_SRC", resolved, key, exp[key]);
    const fn = exp[key];
    exp[key] = function wrappedExport(...args) {
      log("CALL", resolved, key, "ARGS", args);
      try {
        const ret = fn.apply(this, args);
        if (ret && typeof ret.then === "function") {
          return ret.then((v) => {
            log("RET_ASYNC", resolved, key, v);
            return v;
          }, (e) => {
            log("THROW_ASYNC", resolved, key, e && (e.stack || e.message) || e);
            throw e;
          });
        }
        log("RET", resolved, key, ret);
        return ret;
      } catch (e) {
        log("THROW", resolved, key, e && (e.stack || e.message) || e);
        throw e;
      }
    };
  }
  return exp;
}

Module._load = function patchedLoad(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    let resolved = "";
    try {
      resolved = Module._resolveFilename(request, parent, isMain);
    } catch (e) {}
    if (String(resolved).startsWith("/snapshot/chal/src/")) return wrapExports(exp, resolved);
  } catch (e) {
    log("WRAP_ERR", request, e && (e.stack || e.message) || e);
  }
  return exp;
};
