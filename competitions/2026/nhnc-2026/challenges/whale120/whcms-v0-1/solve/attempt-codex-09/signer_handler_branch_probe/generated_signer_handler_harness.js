const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = path.resolve(__dirname, '../../attempt-codex-04');
const probeAttempt = __dirname;
const blobSet = process.env.BLOB_SET || 'whcms-web';
const outName = process.env.OUT_NAME || blobSet;
const outDir = probeAttempt;
fs.mkdirSync(outDir, { recursive: true });

const manifest = JSON.parse(fs.readFileSync(path.join(attempt, 'bytecode_inputs_complete', blobSet, 'manifest.json'), 'utf8'));
const rows = new Map(manifest.map((r) => [r.logical, r]));
const cache = new Map();
const requireLog = [];
const registered = [];
const calls = [];

function localResolve(request, parent) {
  if (request.startsWith('./') || request.startsWith('../')) {
    let p = path.posix.normalize(path.posix.join(path.posix.dirname(parent), request));
    if (!p.endsWith('.js')) p += '.js';
    return p;
  }
  return request;
}

function blobPath(logical) {
  const row = rows.get(logical);
  if (!row) throw new Error('no cached blob for ' + logical);
  return path.join(attempt, row.output);
}

function safeString(x) {
  try {
    if (typeof x === 'function') return `[fn ${x.name || '<anon>'}]`;
    if (Buffer.isBuffer(x)) return `[Buffer ${x.length} ${x.slice(0, 16).toString('hex')}]`;
    return JSON.stringify(x);
  } catch (_) {
    return String(x);
  }
}

const dummyPub = Buffer.concat([
  Buffer.from('WHUOV10\0', 'binary'),
  Buffer.from([251, 16, 24, 40]),
  Buffer.alloc(16, 0x42),
  Buffer.alloc(16 * (1 + 40 + 820), 0),
]);
const dummyPriv = JSON.stringify({
  version: 'WHUOV10-private',
  p: 251,
  m: 16,
  v: 24,
  n: 40,
  instanceId: '42424242424242424242424242424242',
  data: Buffer.alloc(64, 7).toString('hex'),
});
const fakeFs = new Proxy({}, {
  get(_target, prop) {
    if (prop === 'readFileSync') {
      return (file, enc) => {
        calls.push({ op: 'fs.readFileSync', file: String(file), enc: enc || null });
        if (String(file).includes('signer_secret')) return enc ? 'dummysecret\n' : Buffer.from('dummysecret\n');
        if (String(file).includes('uov_public.bin')) return enc ? dummyPub.toString('binary') : Buffer.from(dummyPub);
        if (String(file).includes('uov_private')) return enc ? dummyPriv : Buffer.from(dummyPriv);
        if (String(file).endsWith('.json')) return enc ? dummyPriv : Buffer.from(dummyPriv);
        return fs.readFileSync(file, enc);
      };
    }
    if (prop === 'existsSync') return (file) => (calls.push({ op: 'fs.existsSync', file: String(file) }), true);
    if (prop === 'mkdirSync') return (...args) => (calls.push({ op: 'fs.mkdirSync', args: args.map(safeString) }), undefined);
    if (prop === 'writeFileSync') return (...args) => (calls.push({ op: 'fs.writeFileSync', args: args.map(safeString) }), undefined);
    if (prop in fs) return fs[prop];
    return undefined;
  },
});

function expressFactory() {
  const app = function app(req, res, next) { if (next) next(); };
  for (const method of ['use', 'get', 'post', 'put', 'delete', 'all']) {
    app[method] = (...args) => {
      registered.push({ method, args: args.map(safeString), rawArgs: args });
      return app;
    };
  }
  app.listen = (...args) => {
    registered.push({ method: 'listen', args: args.map(safeString), rawArgs: args });
    return { on() {}, close() {} };
  };
  return app;
}
expressFactory.json = (...args) => {
  registered.push({ method: 'express.json', args: args.map(safeString), rawArgs: args });
  return function jsonMiddleware(req, res, next) { if (next) next(); };
};
expressFactory.urlencoded = (...args) => {
  registered.push({ method: 'express.urlencoded', args: args.map(safeString), rawArgs: args });
  return function urlencodedMiddleware(req, res, next) { if (next) next(); };
};
expressFactory.static = (...args) => {
  registered.push({ method: 'express.static', args: args.map(safeString), rawArgs: args });
  return function staticMiddleware(req, res, next) { if (next) next(); };
};

function makeGenericStub(name) {
  return new Proxy(function stub() {}, {
    get(_target, prop) {
      if (prop === 'then') return undefined;
      return makeGenericStub(`${name}.${String(prop)}`);
    },
    apply(_target, _thisArg, args) {
      calls.push({ op: 'stub.apply', name, args: args.map(safeString) });
      return makeGenericStub(`${name}()`);
    },
    construct(_target, args) {
      calls.push({ op: 'stub.construct', name, args: args.map(safeString) });
      return makeGenericStub(`new ${name}`);
    },
  });
}

function loadModule(logical) {
  logical = localResolve(logical, '/snapshot/chal/src/__root.js');
  if (!logical.startsWith('/snapshot/')) return require(logical);
  if (cache.has(logical)) return cache.get(logical).exports;
  const module = { exports: {}, filename: logical };
  cache.set(logical, module);
  const cd = fs.readFileSync(blobPath(logical));
  const script = new vm.Script(undefined, { filename: logical, cachedData: cd, sourceless: true, displayErrors: true });
  if (script.cachedDataRejected) throw new Error('cached rejected: ' + logical);
  const wrapper = script.runInThisContext({ filename: logical, displayErrors: true });
  const req = (request) => {
    const resolved = localResolve(request, logical);
    requireLog.push({ from: logical, request, resolved });
    if (resolved.startsWith('/snapshot/chal/src/')) return loadModule(resolved);
    if (resolved === 'express') return expressFactory;
    if (resolved === 'fs') return fakeFs;
    if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util'].includes(resolved)) return require(resolved);
    if (resolved === 'http') return { createServer: () => ({ listen() {}, on() {} }) };
    if (resolved === 'net') return require('net');
    if (resolved === 'cookie-parser') return () => function cookieParser(req, res, next) { if (next) next(); };
    if (resolved === 'multer') return Object.assign(() => ({ single: () => (req, res, next) => next && next() }), { diskStorage: (x) => x || {} });
    return makeGenericStub(resolved);
  };
  try {
    wrapper.call(module.exports, module.exports, req, module, logical, path.posix.dirname(logical));
  } catch (e) {
    module.loadError = e && (e.stack || e.message) || String(e);
  }
  return module.exports;
}

function debugFunction(fn) {
  const originalLog = console.log;
  const lines = [];
  console.log = (...args) => { lines.push(args.map(String).join(' ')); originalLog(...args); };
  try { %DebugPrint(fn); } catch (e) { lines.push(`DebugPrintError: ${e.message}`); }
  try { %DisassembleFunction(fn); } catch (e) { lines.push(`DisassembleError: ${e.message}`); }
  console.log = originalLog;
  return lines.join('\n');
}

async function invokeHandler(label, handler, req) {
  const events = [];
  req.headers = req.headers || {};
  req.get = req.get || function getHeader(name) { return this.headers[String(name).toLowerCase()]; };
  req.header = req.header || req.get;
  const res = {
    statusCode: 200,
    headers: {},
    status(c) { events.push(['status', c]); this.statusCode = c; return this; },
    setHeader(k, v) { events.push(['setHeader', k, v]); this.headers[k] = v; return this; },
    json(obj) { events.push(['json', obj]); return this; },
    send(obj) { events.push(['send', obj]); return this; },
    end(obj) { events.push(['end', obj]); return this; },
    redirect(obj) { events.push(['redirect', obj]); return this; },
  };
  try {
    const ret = handler(req, res, (e) => events.push(['next', e && (e.stack || e.message) || e]));
    if (ret && typeof ret.then === 'function') await ret.catch((e) => events.push(['reject', e && (e.stack || e.message) || String(e)]));
    events.push(['return', safeString(ret)]);
  } catch (e) {
    events.push(['throw', e && (e.stack || e.message) || String(e)]);
  }
  return { label, statusCode: res.statusCode, events };
}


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
