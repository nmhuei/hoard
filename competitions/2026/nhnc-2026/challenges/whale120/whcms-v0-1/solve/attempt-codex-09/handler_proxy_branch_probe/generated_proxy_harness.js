const fs = require('fs');
const path = require('path');
const { Readable } = require('stream');
const vm = require('vm');

const attempt = path.resolve(__dirname, '../../attempt-codex-04');
const probeAttempt = __dirname;
const outDir = probeAttempt;
fs.mkdirSync(outDir, { recursive: true });

const extractRoot = path.join(attempt, 'pkg_vfs_extract_all', 'whcms-web');
const manifest = JSON.parse(fs.readFileSync(path.join(extractRoot, 'manifest.json'), 'utf8'));
const byPathType = new Map();
const pathSet = new Set();
function keyFor(p, t) { return `${p}|${t}`; }
for (const row of manifest.files) {
  pathSet.add(row.path);
  byPathType.set(keyFor(row.path, row.type), row);
}

const moduleCache = new Map();
const requireLog = [];
const routeLog = [];
const appLog = [];
const dbLog = [];
const fsLog = [];
const fetchLog = [];

const childProcessLog = [];
const childProcessStub = {
  exec(cmd, opts, cb) {
    childProcessLog.push({ op: 'exec', cmd: String(cmd), opts });
    if (typeof opts === 'function') opts(null, 'CHILD_STDOUT', '');
    if (typeof cb === 'function') cb(null, 'CHILD_STDOUT', '');
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  execSync(cmd, opts) {
    childProcessLog.push({ op: 'execSync', cmd: String(cmd), opts });
    return Buffer.from('CHILD_SYNC_STDOUT\n');
  },
  spawn(cmd, args, opts) {
    childProcessLog.push({ op: 'spawn', cmd: String(cmd), args, opts });
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  spawnSync(cmd, args, opts) {
    childProcessLog.push({ op: 'spawnSync', cmd: String(cmd), args, opts });
    return { status: 0, stdout: Buffer.from('SPAWN_SYNC_STDOUT\n'), stderr: Buffer.alloc(0) };
  },
  execFile(cmd, args, opts, cb) {
    childProcessLog.push({ op: 'execFile', cmd: String(cmd), args, opts });
    if (typeof opts === 'function') opts(null, 'FILE_STDOUT', '');
    if (typeof cb === 'function') cb(null, 'FILE_STDOUT', '');
    return { stdout: { on() {} }, stderr: { on() {} }, on() {}, kill() {} };
  },
  execFileSync(cmd, args, opts) {
    childProcessLog.push({ op: 'execFileSync', cmd: String(cmd), args, opts });
    return Buffer.from('FILE_SYNC_STDOUT\n');
  },
};

let capturedApp = null;

function rowFile(row) {
  return path.isAbsolute(row.outfile) ? row.outfile : path.join(attempt.parents ? attempt : path.resolve(attempt, '..', '..'), row.outfile);
}

function outfilePath(row) {
  return path.isAbsolute(row.outfile) ? row.outfile : path.join(process.cwd(), row.outfile);
}

function hasFile(p) {
  return byPathType.has(keyFor(p, '0')) || byPathType.has(keyFor(p, '1'));
}

function hasJs(p) {
  return byPathType.has(keyFor(p, '0'));
}

function hasJson(p) {
  return byPathType.has(keyFor(p, '1'));
}

function readJson(p) {
  const row = byPathType.get(keyFor(p, '1'));
  if (!row) throw new Error(`no json ${p}`);
  const text = fs.readFileSync(outfilePath(row), 'utf8');
  try {
    return JSON.parse(text);
  } catch (e) {
    return text;
  }
}

function resolveAsFileOrDir(base) {
  const candidates = [base, `${base}.js`, `${base}.json`];
  for (const c of candidates) if (hasJs(c) || hasJson(c)) return c;
  if (pathSet.has(base) || byPathType.has(keyFor(base, '2')) || byPathType.has(keyFor(base, '3'))) {
    const pkgPath = `${base}/package.json`;
    if (hasJson(pkgPath)) {
      try {
        const pkg = readJson(pkgPath);
        if (pkg.main) {
          const r = resolveAsFileOrDir(path.posix.normalize(`${base}/${pkg.main}`));
          if (r) return r;
        }
      } catch (_) {}
    }
    for (const idx of [`${base}/index.js`, `${base}/index.json`]) if (hasJs(idx) || hasJson(idx)) return idx;
  }
  return null;
}

function resolvePackage(request, parent) {
  const parts = request.split('/');
  const pkg = request.startsWith('@') ? `${parts[0]}/${parts[1]}` : parts[0];
  const rest = request.startsWith('@') ? parts.slice(2).join('/') : parts.slice(1).join('/');
  let dir = path.posix.dirname(parent);
  while (dir.startsWith('/snapshot/chal')) {
    const base = path.posix.join(dir, 'node_modules', pkg, rest);
    const r = resolveAsFileOrDir(base);
    if (r) return r;
    if (dir === '/snapshot/chal') break;
    dir = path.posix.dirname(dir);
  }
  return resolveAsFileOrDir(path.posix.join('/snapshot/chal/node_modules', pkg, rest));
}

function resolveReq(request, parent) {
  if (request.startsWith('./') || request.startsWith('../')) {
    return resolveAsFileOrDir(path.posix.normalize(path.posix.join(path.posix.dirname(parent), request)));
  }
  if (request.startsWith('/snapshot/')) return resolveAsFileOrDir(request) || request;
  return resolvePackage(request, parent) || request;
}

function sha256Hex(x) {
  return require('crypto').createHash('sha256').update(String(x)).digest('hex');
}

const dbRows = {
  reader: { id: 2, username: 'reader', role: 'member', password_hash: sha256Hex('readerpw') },
  whale: { id: 1, username: 'whale', role: 'admin', password_hash: sha256Hex('whalepw') },
};
function fakeFileBody(file) {
  const s = String(file);
  if (s.endsWith('/public/assets/style.css') || s.endsWith('/public/assets/realtime.js')) return Buffer.from('asset-ok\n');
  if (s.endsWith('/views/login.html')) return Buffer.from('<form action="/login"></form>\n');
  if (s.includes('/signer_secret')) return Buffer.from('dummysecret\n');
  if (s.includes('/uov_private.json')) return Buffer.from('{"private":"dummy"}\n');
  if (s.includes('/uov_public.bin')) return Buffer.from('WHUOV10');
  if (s.includes('/whcms.sqlite')) return Buffer.from('SQLite format 3\0');
  if (s.includes('/uov-selftest.log')) return Buffer.from('selftest-ok\n');
  return Buffer.from('fake-file\n');
}
function normalizeDbArgs(args) {
  if (args[0] === dbStub) return args.slice(1);
  return args;
}
const dbStub = {
  openDb() {
    dbLog.push({ op: 'openDb' });
    return dbStub;
  },
  async get(...args) {
    const [sql, params = []] = normalizeDbArgs(args);
    dbLog.push({ op: 'get', sql: String(sql), params });
    if (/FROM users/i.test(String(sql))) return dbRows[Array.isArray(params) ? params[0] : undefined] || null;
    if (/FROM posts/i.test(String(sql))) return { id: 1, title: 'hello', body: 'body', author: 'reader', public: 1 };
    return null;
  },
  async all(...args) {
    const [sql, params = []] = normalizeDbArgs(args);
    dbLog.push({ op: 'all', sql: String(sql), params });
    if (/FROM posts/i.test(String(sql))) return [{ id: 1, title: 'hello', body: 'body', author: 'reader', public: 1 }];
    return [];
  },
  async run(...args) {
    const [sql, params = []] = normalizeDbArgs(args);
    dbLog.push({ op: 'run', sql: String(sql), params });
    return { lastID: 77, changes: 1 };
  },
  async close() {
    dbLog.push({ op: 'close' });
  },
};
dbStub.getAsync = dbStub.get;
dbStub.allAsync = dbStub.all;
dbStub.runAsync = dbStub.run;

const fakeFs = new Proxy(Object.create(fs), {
  get(target, prop) {
    if (prop === 'readFileSync') return (file, enc) => {
      fsLog.push({ op: 'readFileSync', file: String(file), enc: enc || null });
      if (String(file).includes('signer_secret')) return enc ? 'dummysecret\n' : Buffer.from('dummysecret\n');
      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');
      if (String(file).includes('/snapshot/chal/views/login.html')) return enc ? '<form action="/login"></form>\n' : Buffer.from('<form action="/login"></form>\n');
      return fs.readFileSync(file, enc);
    };
    if (prop === 'mkdirSync') return (...args) => (fsLog.push({ op: 'mkdirSync', args: args.map(String) }), undefined);
    if (prop === 'existsSync') return (file) => (fsLog.push({ op: 'existsSync', file: String(file) }), true);
    if (prop === 'realpathSync') return (file) => {
      const real = path.posix.normalize(String(file));
      fsLog.push({ op: 'realpathSync', file: String(file), real });
      return real;
    };
    if (prop === 'readdirSync') return (dir) => (fsLog.push({ op: 'readdirSync', dir: String(dir) }), []);
    if (prop === 'renameSync') return (...args) => (fsLog.push({ op: 'renameSync', args: args.map(String) }), undefined);
    if (prop === 'copyFileSync') return (...args) => (fsLog.push({ op: 'copyFileSync', args: args.map(String) }), undefined);
    if (prop === 'writeFileSync') return (...args) => (fsLog.push({ op: 'writeFileSync', args: args.map((x) => typeof x === 'string' ? x : `[${typeof x}]`) }), undefined);
    if (prop === 'unlinkSync') return (...args) => (fsLog.push({ op: 'unlinkSync', args: args.map(String) }), undefined);
    if (prop === 'rmSync') return (...args) => (fsLog.push({ op: 'rmSync', args: args.map(String) }), undefined);
    if (prop === 'statSync') return (...args) => (fsLog.push({ op: 'statSync', args: args.map(String) }), { isFile: () => true, isDirectory: () => false, size: 12 });
    if (prop === 'stat') return (file, cb) => {
      const body = fakeFileBody(file);
      fsLog.push({ op: 'stat', file: String(file), size: body.length });
      process.nextTick(() => cb(null, { isFile: () => true, isDirectory: () => false, size: body.length, mtime: new Date(), ctime: new Date(), birthtime: new Date() }));
    };
    if (prop === 'lstat') return (file, cb) => {
      const body = fakeFileBody(file);
      fsLog.push({ op: 'lstat', file: String(file), size: body.length });
      process.nextTick(() => cb(null, { isFile: () => true, isDirectory: () => false, isSymbolicLink: () => false, size: body.length, mtime: new Date(), ctime: new Date(), birthtime: new Date() }));
    };
    if (prop === 'createReadStream') return (file, opts = {}) => {
      const body = fakeFileBody(file);
      fsLog.push({ op: 'createReadStream', file: String(file), opts });
      const r = new Readable({ read() {} });
      process.nextTick(() => { r.push(body); r.push(null); });
      return r;
    };
    if (prop in target) return target[prop];
    return undefined;
  },
});

function serverStub() {
  const s = { on() { return s; }, listen() { return s; }, close() { return s; } };
  return s;
}
const httpStub = Object.assign({}, require('http'), { createServer: () => serverStub() });
const netStub = Object.assign({}, require('net'), { createServer: () => serverStub(), connect: () => serverStub(), createConnection: () => serverStub() });

global.fetch = async (url, opts = {}) => {
  fetchLog.push({ url: String(url), opts: { method: opts.method, headers: opts.headers, body: opts.body } });
  return { ok: true, status: 200, async json() { return { token: 'FAKE.REALTIME.TOKEN' }; }, async text() { return '{"token":"FAKE.REALTIME.TOKEN"}'; } };
};

function wrapExpress(realExpress) {
  function wrappedExpress(...args) {
    const app = realExpress(...args);
    capturedApp = app;
    for (const method of ['use', 'get', 'post', 'put', 'delete', 'all']) {
      const orig = app[method].bind(app);
      app[method] = (...a) => {
        routeLog.push({ method, args: a.map((x) => typeof x === 'function' ? `[fn ${x.name || '<anon>'}]` : String(x)), rawArgs: a });
        return orig(...a);
      };
    }
    for (const method of ['set', 'engine', 'disable', 'enable', 'listen']) {
      if (typeof app[method] !== 'function') continue;
      const orig = app[method].bind(app);
      app[method] = (...a) => {
        appLog.push({ method, args: a.map((x) => typeof x === 'function' ? '[fn]' : String(x)) });
        if (method === 'listen') return serverStub();
        return orig(...a);
      };
    }
    return app;
  }
  Object.assign(wrappedExpress, realExpress);
  return wrappedExpress;
}

function requireFrom(parent, request) {
  const resolved = resolveReq(request, parent);
  requireLog.push({ from: parent, request, resolved });
  if (resolved === '/snapshot/chal/src/db.js') return dbStub;
  if (resolved === 'fs') return fakeFs;
  if (resolved === 'http') return httpStub;
  if (resolved === 'net') return netStub;
  if (resolved === 'child_process') return childProcessStub;
  if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved)) return require(resolved);
  if (resolved === 'express') throw new Error('express did not resolve to VFS');
  const loaded = loadAny(resolved);
  if (request === 'express') return wrapExpress(loaded);
  return loaded;
}

function loadAny(logical) {
  if (moduleCache.has(logical)) return moduleCache.get(logical).exports;
  if (hasJson(logical)) {
    const module = { exports: readJson(logical), filename: logical };
    moduleCache.set(logical, module);
    return module.exports;
  }
  if (!hasJs(logical)) throw new Error(`cannot load ${logical}`);
  const module = { exports: {}, filename: logical };
  moduleCache.set(logical, module);
  const row = byPathType.get(keyFor(logical, '0'));
  const cd = fs.readFileSync(outfilePath(row));
  const script = new vm.Script(undefined, { filename: logical, cachedData: cd, sourceless: true, displayErrors: true });
  if (script.cachedDataRejected) throw new Error(`cached rejected: ${logical}`);
  const wrapper = script.runInThisContext({ filename: logical, displayErrors: true });
  wrapper.call(module.exports, module.exports, (r) => requireFrom(logical, r), module, logical, path.posix.dirname(logical));
  return module.exports;
}

function makeRes() {
  const events = [];
  const headers = {};
  return {
    events, statusCode: 200, locals: {}, headers, headersSent: false,
    status(c) { events.push(['status', c]); this.statusCode = c; return this; },
    json(x) { events.push(['json', x]); return this; },
    send(x) { events.push(['send', x]); return this; },
    write(x) { events.push(['write', typeof x === 'string' ? x.slice(0, 300) : `[${typeof x}]`]); return true; },
    end(x) { events.push(['end', x ? (typeof x === 'string' ? x.slice(0, 500) : `[${typeof x}]`) : x]); this.headersSent = true; return this; },
    redirect(x) { events.push(['redirect', x]); return this; },
    cookie(...x) { events.push(['cookie', ...x]); return this; },
    clearCookie(...x) { events.push(['clearCookie', ...x]); return this; },
    render(...x) { events.push(['render', ...x]); return this; },
    sendFile(...x) { events.push(['sendFile', ...x]); return this; },
    setHeader(k, v) { events.push(['setHeader', k, v]); headers[String(k).toLowerCase()] = v; return this; },
    getHeader(k) { return headers[String(k).toLowerCase()]; },
    removeHeader(k) { delete headers[String(k).toLowerCase()]; },
    writeHead(c, h) { events.push(['writeHead', c, h]); this.statusCode = c; Object.assign(headers, h || {}); return this; },
    on(...x) { events.push(['on', ...x.map((v) => typeof v === 'function' ? '[fn]' : String(v))]); return this; },
    once(...x) { events.push(['once', ...x.map((v) => typeof v === 'function' ? '[fn]' : String(v))]); return this; },
    emit(...x) { events.push(['emit', ...x.map(String)]); return false; },
    removeListener(...x) { events.push(['removeListener', ...x.map((v) => typeof v === 'function' ? '[fn]' : String(v))]); return this; },
  };
}

async function invokeRoute(label, method, routePath, req, startIndex = 0) {
  const layer = capturedApp && capturedApp._router && capturedApp._router.stack.find((l) => l.route && l.route.path === routePath && l.route.methods[method]);
  if (!layer) return { label, missing: true };
  const stack = layer.route.stack.map((l) => l.handle);
  const res = makeRes();
  let i = startIndex;
  async function next(err) {
    if (err) { res.events.push(['next-error', err && (err.stack || err.message) || String(err)]); return; }
    const fn = stack[i++];
    if (!fn) return;
    try {
      const ret = fn(req, res, next);
      if (ret && typeof ret.then === 'function') await ret.catch((e) => res.events.push(['reject', e && (e.stack || e.message) || String(e)]));
    } catch (e) {
      res.events.push(['throw', e && (e.stack || e.message) || String(e)]);
    }
  }
  await next();
  return { label, statusCode: res.statusCode, events: res.events, finalUser: req.user || null, startIndex };
}

async function invokeApp(label, req) {
  if (!capturedApp) return { label, missingApp: true };
  const res = makeRes();
  await new Promise((resolve) => {
    const timer = setTimeout(() => {
      res.events.push(['timeout']);
      resolve();
    }, 500);
    try {
      capturedApp.handle(req, res, (err) => {
        clearTimeout(timer);
        if (err) res.events.push(['final-next-error', err && (err.stack || err.message) || String(err)]);
        else res.events.push(['final-next']);
        resolve();
      });
    } catch (e) {
      clearTimeout(timer);
      res.events.push(['throw', e && (e.stack || e.message) || String(e)]);
      resolve();
    }
  });
  return { label, statusCode: res.statusCode, events: res.events, finalUser: req.user || null, cookies: req.cookies || null };
}


(async () => {
  const accessLog = [];
  function logAccess(kind, prop) {
    if (typeof prop === 'symbol') return;
    accessLog.push({ kind, prop: String(prop) });
  }
  const richValues = {
    debug: '1',
    dev: '1',
    test: '1',
    admin: '1',
    preview: '1',
    raw: '1',
    download: '1',
    render: '1',
    file: '/flag.txt',
    filename: '/flag.txt',
    path: '/flag.txt',
    filepath: '/flag.txt',
    name: 'x;readflag>&4;.png',
    folder: 'x;readflag>&4;.png',
    dir: '/app/uploads/whale',
    url: 'http://127.0.0.1:9100/sign-token',
    uri: 'http://127.0.0.1:9100/sign-token',
    target: 'http://127.0.0.1:9100/sign-token',
    cmd: '/readflag',
    command: '/readflag',
    exec: '/readflag',
    shell: '/readflag',
    username: 'whale',
    user: 'whale',
    role: 'admin',
    password: '',
    public: '1',
    id: '1',
    post: '1',
    key: '1',
    token: '1',
    signer: 'http://127.0.0.1:9100/sign-token',
  };
  const exposedKeys = Object.keys(richValues);
  function magicObject(kind, extra = {}) {
    const target = Object.assign({}, richValues, extra);
    return new Proxy(target, {
      get(obj, prop) {
        if (prop === Symbol.toStringTag) return 'Object';
        if (prop === 'toString') return () => '1';
        if (prop === 'valueOf') return () => '1';
        if (prop === 'inspect') return () => '1';
        if (prop === 'then') return undefined;
        logAccess(kind, prop);
        if (prop in obj) return obj[prop];
        return '1';
      },
      has(obj, prop) { logAccess(`${kind}:has`, prop); return true; },
      ownKeys() { accessLog.push({ kind: `${kind}:ownKeys` }); return exposedKeys; },
      getOwnPropertyDescriptor(obj, prop) {
        if (typeof prop === 'symbol') return undefined;
        return { enumerable: true, configurable: true, value: prop in obj ? obj[prop] : '1' };
      },
      set(obj, prop, value) { logAccess(`${kind}:set`, prop); obj[prop] = value; return true; },
    });
  }
  function makeReq(label, spec = {}) {
    const headers = magicObject(`${label}:headers`, {
      cookie: '',
      'x-whcms-internal': 'dummysecret',
      'x-debug': '1',
      host: '127.0.0.1',
    });
    return Object.assign({
      method: 'GET',
      url: '/',
      originalUrl: '/',
      path: '/',
      headers,
      cookies: magicObject(`${label}:cookies`),
      query: magicObject(`${label}:query`),
      body: magicObject(`${label}:body`),
      params: magicObject(`${label}:params`),
      file: magicObject(`${label}:file`, { originalname: 'x.png', filename: 'x.png', path: '/tmp/x.png', destination: '/tmp' }),
      files: [magicObject(`${label}:files0`)],
      get(n) { accessLog.push({ kind: `${label}:req.get`, prop: String(n) }); return headers[String(n).toLowerCase()] || '1'; },
      header(n) { accessLog.push({ kind: `${label}:req.header`, prop: String(n) }); return headers[String(n).toLowerCase()] || '1'; },
      accepts() { accessLog.push({ kind: `${label}:req.accepts` }); return 'html'; },
      is() { accessLog.push({ kind: `${label}:req.is` }); return true; },
    }, spec);
  }
  let loadError = null;
  try { loadAny('/snapshot/chal/src/server.js'); } catch (e) { loadError = e && (e.stack || e.message) || String(e); }
  const routeSummary = capturedApp && capturedApp._router
    ? capturedApp._router.stack.filter((l) => l.route).map((l) => ({ path: l.route.path, methods: l.route.methods, stack: l.route.stack.length }))
    : [];
  const handlerSources = [];
  if (capturedApp && capturedApp._router) {
    for (const layer of capturedApp._router.stack) {
      if (!layer.route) continue;
      for (const st of layer.route.stack) {
        const fn = st.handle;
        handlerSources.push({
          path: layer.route.path,
          methods: layer.route.methods,
          name: fn && fn.name || '',
          length: fn && fn.length,
          ownKeys: fn ? Object.getOwnPropertyNames(fn) : [],
          str: fn ? Function.prototype.toString.call(fn).slice(0, 2000) : '',
        });
      }
    }
  }
  const directRuns = [];
  for (const [label, method, routePath, req, startIndex] of [
    ['root direct magic', 'get', '/', makeReq('root', { method: 'GET', url: '/', originalUrl: '/', path: '/' }), 0],
    ['post direct magic', 'get', '/post/:id', makeReq('post', { method: 'GET', url: '/post/1', originalUrl: '/post/1', path: '/post/1', params: magicObject('post:params', { id: '1' }) }), 0],
    ['login direct magic', 'get', '/login', makeReq('login', { method: 'GET', url: '/login?debug=1&file=/flag.txt', originalUrl: '/login?debug=1&file=/flag.txt', path: '/login' }), 0],
    ['public-key direct magic', 'get', '/public-key', makeReq('public-key', { method: 'GET', url: '/public-key?file=/flag.txt&debug=1', originalUrl: '/public-key?file=/flag.txt&debug=1', path: '/public-key' }), 0],
    ['dashboard unauth magic', 'get', '/dashboard', makeReq('dashboard', { method: 'GET', url: '/dashboard?debug=1&file=/flag.txt', originalUrl: '/dashboard?debug=1&file=/flag.txt', path: '/dashboard', cookies: {} }), 0],
    ['upload unauth magic', 'post', '/upload', makeReq('upload', { method: 'POST', url: '/upload?debug=1', originalUrl: '/upload?debug=1', path: '/upload', cookies: {} }), 0],
    ['posts unauth magic', 'post', '/dashboard/posts', makeReq('posts', { method: 'POST', url: '/dashboard/posts?debug=1', originalUrl: '/dashboard/posts?debug=1', path: '/dashboard/posts', cookies: {} }), 0],
  ]) {
    directRuns.push(await invokeRoute(label, method, routePath, req, startIndex));
  }
  const appRuns = [];
  for (const [label, req] of [
    ['app root magic', makeReq('app-root', { method: 'GET', url: '/?debug=1&file=/flag.txt', originalUrl: '/?debug=1&file=/flag.txt', path: '/' })],
    ['app post magic', makeReq('app-post', { method: 'GET', url: '/post/1?debug=1&file=/flag.txt', originalUrl: '/post/1?debug=1&file=/flag.txt', path: '/post/1' })],
    ['app login magic', makeReq('app-login', { method: 'GET', url: '/login?debug=1&file=/flag.txt&username=whale&role=admin', originalUrl: '/login?debug=1&file=/flag.txt&username=whale&role=admin', path: '/login' })],
    ['app public-key magic', makeReq('app-pubkey', { method: 'GET', url: '/public-key?debug=1&file=/flag.txt&url=http://127.0.0.1:9100/sign-token', originalUrl: '/public-key?debug=1&file=/flag.txt&url=http://127.0.0.1:9100/sign-token', path: '/public-key' })],
    ['app dashboard unauth magic', makeReq('app-dash', { method: 'GET', url: '/dashboard?debug=1&file=/flag.txt', originalUrl: '/dashboard?debug=1&file=/flag.txt', path: '/dashboard', cookies: {} })],
    ['app upload unauth magic', makeReq('app-upload', { method: 'POST', url: '/upload?debug=1&file=/flag.txt', originalUrl: '/upload?debug=1&file=/flag.txt', path: '/upload', cookies: {} })],
  ]) {
    appRuns.push(await invokeApp(label, req));
  }
  const allText = JSON.stringify({ directRuns, appRuns, dbLog, fsLog, fetchLog, childProcessLog, accessLog, handlerSources });
  const report = {
    loadError,
    routeSummary,
    handlerSources,
    directRuns,
    appRuns,
    dbLog,
    fsLog,
    fetchLog,
    childProcessLog,
    accessLog,
    termCounts: Object.fromEntries(['readflag','flag.txt','/flag','child_process','exec','spawn','sign-token','signer_secret','uov_private','sendFile','fetch'].map(t => [t, allText.toLowerCase().split(t.toLowerCase()).length - 1])),
  };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  const summary = {
    loadError,
    routeSummary,
    handlerSourceKinds: handlerSources.map(h => ({ path: h.path, name: h.name, strHead: h.str.slice(0, 80) })),
    directRunLabels: directRuns.map(r => ({ label: r.label, statusCode: r.statusCode, events: (r.events || []).slice(0, 10) })),
    appRunLabels: appRuns.map(r => ({ label: r.label, statusCode: r.statusCode, events: (r.events || []).slice(0, 10) })),
    dbSql: dbLog.map(r => r.sql || r.op).filter(Boolean),
    fsOps: fsLog.map(r => ({ op: r.op, file: r.file, args: r.args })).slice(-80),
    fetchLog,
    childProcessLog,
    accessedProps: Array.from(new Set(accessLog.map(x => `${x.kind}.${x.prop || ''}`))).slice(0, 300),
    termCounts: report.termCounts,
  };
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
})();
