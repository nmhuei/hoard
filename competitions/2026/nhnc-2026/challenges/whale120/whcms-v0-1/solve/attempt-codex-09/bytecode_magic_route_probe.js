const fs = require('fs');
const path = require('path');
const vm = require('vm');

const chal = '/work';
const attempt = path.join(chal, 'solve/attempt-codex-09');
const outDir = path.join(attempt, 'bytecode_magic_route_probe');
fs.mkdirSync(outDir, { recursive: true });

const manifest = JSON.parse(fs.readFileSync(path.join(chal, 'solve/attempt-codex-04/bytecode_inputs_complete/whcms-web/manifest.json'), 'utf8'));
const rows = new Map(manifest.map((r) => [r.logical, r]));
const cache = new Map();
const registered = [];
const calls = [];
const requires = [];
const fsLog = [];
const dbLog = [];

function log(op, detail) {
  calls.push({ op, detail });
}

function magic(name) {
  const fn = function magicFn() {
    log('call', { name, args: Array.from(arguments).map(describe) });
    return magic(`${name}()`);
  };
  return new Proxy(fn, {
    get(_target, prop) {
      if (prop === 'then') return undefined;
      if (prop === Symbol.toPrimitive) return () => name;
      if (prop === 'toString') return () => `[magic ${name}]`;
      if (prop === 'valueOf') return () => 1;
      if (prop === 'inspect') return () => `[magic ${name}]`;
      return magic(`${name}.${String(prop)}`);
    },
    apply(_target, _thisArg, args) {
      log('apply', { name, args: args.map(describe) });
      return magic(`${name}()`);
    },
    construct(_target, args) {
      log('construct', { name, args: args.map(describe) });
      return magic(`new ${name}`);
    },
  });
}

function describe(x) {
  if (typeof x === 'function') return `[fn ${x.name || '<anon>'}]`;
  if (Buffer.isBuffer(x)) return `[Buffer ${x.length}]`;
  if (x && typeof x === 'object') {
    try {
      return JSON.stringify(x).slice(0, 200);
    } catch (_) {
      return `[object ${x.constructor && x.constructor.name || 'Object'}]`;
    }
  }
  return String(x);
}

function middleware(name) {
  const fn = function(req, res, next) {
    log('middleware', { name });
    if (typeof next === 'function') next();
  };
  Object.defineProperty(fn, 'name', { value: name.replace(/[^A-Za-z0-9_$]/g, '_').slice(0, 60) || 'mw' });
  return fn;
}

function expressFactory() {
  log('expressFactory', {});
  const app = function app(req, res, next) {
    if (typeof next === 'function') next();
  };
  app.locals = {};
  for (const method of ['use', 'get', 'post', 'put', 'delete', 'patch', 'options', 'head', 'all']) {
    app[method] = (...args) => {
      registered.push({ kind: 'app', method, args: args.map(describe) });
      return app;
    };
  }
  app.set = (...args) => (registered.push({ kind: 'app', method: 'set', args: args.map(describe) }), app);
  app.disable = (...args) => (registered.push({ kind: 'app', method: 'disable', args: args.map(describe) }), app);
  app.enable = (...args) => (registered.push({ kind: 'app', method: 'enable', args: args.map(describe) }), app);
  app.listen = (...args) => {
    registered.push({ kind: 'app', method: 'listen', args: args.map(describe) });
    return magic('httpServer');
  };
  app.route = (routePath) => {
    registered.push({ kind: 'app', method: 'route', args: [describe(routePath)] });
    const route = {};
    for (const m of ['get', 'post', 'put', 'delete', 'patch', 'options', 'head', 'all']) {
      route[m] = (...handlers) => {
        registered.push({ kind: 'route', method: m, args: [describe(routePath), ...handlers.map(describe)] });
        return route;
      };
    }
    return route;
  };
  return new Proxy(app, {
    get(target, prop) {
      if (prop in target) return target[prop];
      return magic(`app.${String(prop)}`);
    },
  });
}

function expressStaticFactory() {
  const base = expressFactory;
  base.json = (...args) => (registered.push({ kind: 'express', method: 'json', args: args.map(describe) }), middleware('express.json'));
  base.urlencoded = (...args) => (registered.push({ kind: 'express', method: 'urlencoded', args: args.map(describe) }), middleware('express.urlencoded'));
  base.raw = (...args) => (registered.push({ kind: 'express', method: 'raw', args: args.map(describe) }), middleware('express.raw'));
  base.text = (...args) => (registered.push({ kind: 'express', method: 'text', args: args.map(describe) }), middleware('express.text'));
  base.static = (...args) => (registered.push({ kind: 'express', method: 'static', args: args.map(describe) }), middleware('express.static'));
  base.Router = (...args) => (registered.push({ kind: 'express', method: 'Router', args: args.map(describe) }), expressFactory());
  return new Proxy(base, {
    get(target, prop) {
      if (prop in target) return target[prop];
      return (...args) => (registered.push({ kind: 'express', method: String(prop), args: args.map(describe) }), middleware(`express.${String(prop)}`));
    },
  });
}

const fakeFs = new Proxy({}, {
  get(_target, prop) {
    if (prop === 'readFileSync') return (file, enc) => {
      fsLog.push({ op: 'readFileSync', file: String(file), enc: enc || null });
      if (String(file).includes('signer_secret')) return enc ? 'dummysecret\n' : Buffer.from('dummysecret\n');
      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');
      return fs.readFileSync(file, enc);
    };
    if (prop === 'existsSync') return (file) => (fsLog.push({ op: 'existsSync', file: String(file) }), true);
    if (prop === 'mkdirSync') return (...args) => (fsLog.push({ op: 'mkdirSync', args: args.map(describe) }), undefined);
    if (prop === 'writeFileSync') return (...args) => (fsLog.push({ op: 'writeFileSync', args: args.map(describe) }), undefined);
    if (prop === 'appendFileSync') return (...args) => (fsLog.push({ op: 'appendFileSync', args: args.map(describe) }), undefined);
    if (prop === 'readdirSync') return (dir) => (fsLog.push({ op: 'readdirSync', dir: String(dir) }), []);
    if (prop === 'statSync') return (file) => (fsLog.push({ op: 'statSync', file: String(file) }), { size: 1, isFile: () => true, isDirectory: () => false });
    if (prop in fs) return fs[prop];
    return magic(`fs.${String(prop)}`);
  },
});

const dbStub = {
  async get(sql, params = []) {
    dbLog.push({ op: 'get', sql: String(sql), params });
    return null;
  },
  async all(sql, params = []) {
    dbLog.push({ op: 'all', sql: String(sql), params });
    return [];
  },
  async run(sql, params = []) {
    dbLog.push({ op: 'run', sql: String(sql), params });
    return { lastID: 1, changes: 1 };
  },
  get(sql, params = []) {
    dbLog.push({ op: 'getSync', sql: String(sql), params });
    return null;
  },
  all(sql, params = []) {
    dbLog.push({ op: 'allSync', sql: String(sql), params });
    return [];
  },
  run(sql, params = []) {
    dbLog.push({ op: 'runSync', sql: String(sql), params });
    return { lastID: 1, changes: 1 };
  },
};

function localResolve(request, parent) {
  if (request.startsWith('./') || request.startsWith('../')) {
    let p = path.posix.normalize(path.posix.join(path.posix.dirname(parent), request));
    if (!p.endsWith('.js')) p += '.js';
    return p;
  }
  return request;
}

function loadModule(logical) {
  logical = localResolve(logical, '/snapshot/chal/src/__root.js');
  if (logical === '/snapshot/chal/src/db.js') return dbStub;
  if (!logical.startsWith('/snapshot/')) return require(logical);
  if (cache.has(logical)) return cache.get(logical).exports;
  const module = { exports: {}, filename: logical };
  cache.set(logical, module);
  const row = rows.get(logical);
  if (!row) throw new Error(`no cached row for ${logical}`);
  const cd = fs.readFileSync(path.join(chal, 'solve/attempt-codex-04', row.output));
  const script = new vm.Script(undefined, { filename: logical, cachedData: cd, sourceless: true, displayErrors: true });
  if (script.cachedDataRejected) throw new Error(`cached rejected: ${logical}`);
  const wrapper = script.runInThisContext({ filename: logical, displayErrors: true });
  const req = (request) => {
    const resolved = localResolve(request, logical);
    requires.push({ from: logical, request, resolved });
    if (resolved.startsWith('/snapshot/chal/src/')) return loadModule(resolved);
    if (resolved === 'express') return expressStaticFactory();
    if (resolved === 'cookie-parser') return (...args) => (registered.push({ kind: 'module', method: 'cookie-parser', args: args.map(describe) }), middleware('cookie-parser'));
    if (resolved === 'multer') {
      const multer = (...args) => {
        registered.push({ kind: 'module', method: 'multer', args: args.map(describe) });
        return {
          single: (name) => (registered.push({ kind: 'multer', method: 'single', args: [describe(name)] }), middleware(`multer.single.${name}`)),
          array: (name) => (registered.push({ kind: 'multer', method: 'array', args: [describe(name)] }), middleware(`multer.array.${name}`)),
          fields: (name) => (registered.push({ kind: 'multer', method: 'fields', args: [describe(name)] }), middleware(`multer.fields.${name}`)),
          any: () => (registered.push({ kind: 'multer', method: 'any', args: [] }), middleware('multer.any')),
        };
      };
      multer.diskStorage = (opts) => (registered.push({ kind: 'multer', method: 'diskStorage', args: [describe(opts)] }), opts || {});
      return multer;
    }
    if (resolved === 'fs') return fakeFs;
    if (resolved === 'http') return { createServer: (...args) => (registered.push({ kind: 'http', method: 'createServer', args: args.map(describe) }), magic('http.server')) };
    if (resolved === 'net') return {
      connect: (...args) => (registered.push({ kind: 'net', method: 'connect', args: args.map(describe) }), magic('net.socket')),
      createConnection: (...args) => (registered.push({ kind: 'net', method: 'createConnection', args: args.map(describe) }), magic('net.socket')),
    };
    if (['crypto', 'path', 'url', 'buffer', 'stream', 'util', 'events', 'querystring'].includes(resolved)) return require(resolved);
    return magic(`module.${resolved}`);
  };
  try {
    wrapper.call(module.exports, module.exports, req, module, logical, path.posix.dirname(logical));
  } catch (e) {
    module.loadError = e && (e.stack || e.message) || String(e);
  }
  return module.exports;
}

loadModule('/snapshot/chal/src/server.js');
const report = {
  loadErrors: Array.from(cache.entries()).map(([logical, mod]) => ({ logical, loadError: mod.loadError || null, exportKeys: Object.keys(mod.exports || {}) })),
  registered,
  routeLike: registered.filter((r) => ['get', 'post', 'put', 'delete', 'patch', 'options', 'head', 'all', 'use'].includes(r.method)),
  requires,
  fsLog,
  dbLog,
  calls: calls.slice(0, 500),
};
fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify({
  loadErrors: report.loadErrors,
  routeLike: report.routeLike,
  fsLog,
  dbLog,
  requireCount: requires.length,
  registeredCount: registered.length,
}, null, 2) + '\n');
console.log(JSON.stringify({
  loadErrors: report.loadErrors,
  routeLike: report.routeLike,
  registeredCount: registered.length,
  requireCount: requires.length,
}, null, 2));
