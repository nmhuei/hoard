const fs = require('fs');
const Module = require('module');
const http = require('http');

const OUT = process.env.WHCMS_AUTH_TRACE_OUT || '/work/solve/attempt-codex-03/deep_auth_cookie_probe/trace.jsonl';
fs.mkdirSync(require('path').dirname(OUT), { recursive: true });

function safe(value, depth = 0) {
  if (depth > 2) return '[depth]';
  if (value === null || value === undefined) return value;
  const t = typeof value;
  if (t === 'string') return value.length > 240 ? value.slice(0, 240) + '...' : value;
  if (t === 'number' || t === 'boolean') return value;
  if (t === 'function') return `[function ${value.name || 'anonymous'}]`;
  if (Buffer.isBuffer(value)) return `[buffer ${value.length}]`;
  if (value && value.constructor && value.constructor.name === 'IncomingMessage') {
    return {
      kind: 'req',
      method: value.method,
      url: value.url,
      headers: {
        cookie: value.headers && value.headers.cookie,
        content_type: value.headers && value.headers['content-type'],
      },
      cookies: safe(value.cookies, depth + 1),
      signedCookies: safe(value.signedCookies, depth + 1),
      query: safe(value.query, depth + 1),
      body: safe(value.body, depth + 1),
      user: safe(value.user, depth + 1),
    };
  }
  if (value && value.constructor && value.constructor.name === 'ServerResponse') {
    return { kind: 'res', statusCode: value.statusCode };
  }
  if (Array.isArray(value)) return value.slice(0, 10).map(v => safe(v, depth + 1));
  const out = {};
  for (const k of Object.keys(value).slice(0, 20)) {
    if (k === 'socket' || k === 'client' || k === 'connection' || k === 'res' || k === 'req') continue;
    try { out[k] = safe(value[k], depth + 1); } catch (e) { out[k] = `[throw ${e.message}]`; }
  }
  return out;
}

function log(event, data) {
  try {
    fs.appendFileSync(OUT, JSON.stringify({
      ts: Date.now(),
      event,
      data: safe(data),
    }) + '\n');
  } catch (e) {}
}

const origCreateServer = http.createServer;
http.createServer = function patchedCreateServer(options, listener) {
  let realListener = listener;
  let realOptions = options;
  if (typeof options === 'function') {
    realListener = options;
    realOptions = undefined;
  }
  if (typeof realListener === 'function') {
    const wrapped = function(req, res) {
      log('http.request.start', { method: req.method, url: req.url, cookie: req.headers.cookie });
      res.on('finish', () => {
        log('http.request.finish', {
          method: req.method,
          url: req.url,
          statusCode: res.statusCode,
          setCookie: res.getHeader && res.getHeader('set-cookie'),
          cookies: req.cookies,
          signedCookies: req.signedCookies,
          user: req.user,
          body: req.body,
          query: req.query,
        });
      });
      return realListener.apply(this, arguments);
    };
    if (realOptions === undefined) return origCreateServer.call(this, wrapped);
    return origCreateServer.call(this, realOptions, wrapped);
  }
  return origCreateServer.apply(this, arguments);
};

function wrapAuthExport(name, fn) {
  if (typeof fn !== 'function') return fn;
  return function wrappedAuthExport() {
    const args = Array.prototype.slice.call(arguments);
    log('auth.call', { name, args });
    try {
      const ret = fn.apply(this, arguments);
      if (ret && typeof ret.then === 'function') {
        return ret.then(v => {
          log('auth.resolve', { name, value: v });
          return v;
        }, e => {
          log('auth.reject', { name, error: e && (e.stack || e.message || String(e)) });
          throw e;
        });
      }
      log('auth.return', { name, value: ret });
      return ret;
    } catch (e) {
      log('auth.throw', { name, error: e && (e.stack || e.message || String(e)) });
      throw e;
    }
  };
}

function wrapAuthModule(resolved, exp) {
  if (resolved !== '/snapshot/chal/src/auth.js' || !exp || typeof exp !== 'object') return exp;
  for (const k of Object.keys(exp)) exp[k] = wrapAuthExport(k, exp[k]);
  log('auth.module.wrapped', { keys: Object.keys(exp) });
  return exp;
}

const origLoad = Module._load;
Module._load = function patchedLoad(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    const resolved = Module._resolveFilename(request, parent, isMain);
    wrapAuthModule(resolved, exp);
  } catch (e) {}
  return exp;
};

log('hook.loaded', { pid: process.pid, argv: process.argv });
