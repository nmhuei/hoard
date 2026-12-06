const fs = require('fs');
const path = require('path');
const vm = require('vm');
const v8 = require('v8');

if (process.env.BYTECODE_FILTER) {
  v8.setFlagsFromString('--print-bytecode');
  v8.setFlagsFromString(`--print-bytecode-filter=${process.env.BYTECODE_FILTER}`);
}

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const extractRoot = path.join(prevAttempt, 'pkg_vfs_extract_all', 'whcms-web');
const manifest = JSON.parse(fs.readFileSync(path.join(extractRoot, 'manifest.json'), 'utf8'));
const byPathType = new Map();
const pathSet = new Set();
for (const row of manifest.files) {
  pathSet.add(row.path);
  byPathType.set(`${row.path}|${row.type}`, row);
}
const cache = new Map();
const routes = [];

function outfilePath(row) {
  return path.isAbsolute(row.outfile) ? row.outfile : path.join(challenge, row.outfile);
}
function hasJs(p) { return byPathType.has(`${p}|0`); }
function hasJson(p) { return byPathType.has(`${p}|1`); }
function readJson(p) {
  const txt = fs.readFileSync(outfilePath(byPathType.get(`${p}|1`)), 'utf8');
  try { return JSON.parse(txt); } catch (_) { return txt; }
}
function resolveAsFileOrDir(base) {
  for (const c of [base, `${base}.js`, `${base}.json`]) if (hasJs(c) || hasJson(c)) return c;
  if (pathSet.has(base) || byPathType.has(`${base}|2`) || byPathType.has(`${base}|3`)) {
    const pkg = `${base}/package.json`;
    if (hasJson(pkg)) {
      const obj = readJson(pkg);
      if (obj.main) {
        const r = resolveAsFileOrDir(path.posix.normalize(`${base}/${obj.main}`));
        if (r) return r;
      }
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
    const r = resolveAsFileOrDir(path.posix.join(dir, 'node_modules', pkg, rest));
    if (r) return r;
    if (dir === '/snapshot/chal') break;
    dir = path.posix.dirname(dir);
  }
  return resolveAsFileOrDir(path.posix.join('/snapshot/chal/node_modules', pkg, rest));
}
function resolveReq(request, parent) {
  if (request.startsWith('./') || request.startsWith('../')) return resolveAsFileOrDir(path.posix.normalize(path.posix.join(path.posix.dirname(parent), request)));
  if (request.startsWith('/snapshot/')) return resolveAsFileOrDir(request) || request;
  return resolvePackage(request, parent) || request;
}

const dbStub = {
  openDb() { return dbStub; },
  async get(sql, params) {
    return { id: 2, username: 'reader', role: 'member', password_hash: require('crypto').createHash('sha256').update('pw').digest('hex') };
  },
  async all() { return []; },
  async run() { return { lastID: 1, changes: 1 }; },
};
dbStub.getAsync = dbStub.get;
dbStub.allAsync = dbStub.all;
dbStub.runAsync = dbStub.run;

function fakeServer() { return { on() { return this; }, listen() { return this; }, close() { return this; } }; }
function fakeExpress() {
  const app = {};
  for (const m of ['use', 'get', 'post', 'all']) {
    app[m] = (...args) => { routes.push({ method: m, args }); return app; };
  }
  app.set = app.engine = app.disable = app.enable = () => app;
  app.listen = () => fakeServer();
  return app;
}
fakeExpress.static = () => function staticStub(_req, _res, next) { if (next) next(); };
fakeExpress.urlencoded = () => function urlencodedStub(_req, _res, next) { if (next) next(); };
fakeExpress.json = () => function jsonStub(_req, _res, next) { if (next) next(); };

function loadAny(logical) {
  if (cache.has(logical)) return cache.get(logical).exports;
  if (hasJson(logical)) {
    const mod = { exports: readJson(logical), filename: logical };
    cache.set(logical, mod);
    return mod.exports;
  }
  if (!hasJs(logical)) throw new Error(`no js ${logical}`);
  const mod = { exports: {}, filename: logical };
  cache.set(logical, mod);
  const row = byPathType.get(`${logical}|0`);
  const script = new vm.Script(undefined, { filename: logical, cachedData: fs.readFileSync(outfilePath(row)), sourceless: true });
  if (script.cachedDataRejected) throw new Error(`cached data rejected ${logical}`);
  const wrapper = script.runInThisContext({ filename: logical });
  const req = (request) => {
    const resolved = resolveReq(request, logical);
    if (resolved === '/snapshot/chal/src/db.js') return dbStub;
    if (request === 'express') return fakeExpress;
    if (request === 'cookie-parser') return () => function cookieStub(_req, _res, next) { if (next) next(); };
    if (request === 'multer') {
      const m = () => ({ single: () => function multerStub(_req, _res, next) { if (next) next(); } });
      m.diskStorage = () => ({});
      return m;
    }
    if (resolved === 'http') return Object.assign({}, require('http'), { createServer: fakeServer });
    if (resolved === 'net') return Object.assign({}, require('net'), { createServer: fakeServer, connect: fakeServer, createConnection: fakeServer });
    if (['crypto', 'fs', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert'].includes(resolved)) return require(resolved);
    if (resolved.startsWith('/snapshot/')) return loadAny(resolved);
    return {};
  };
  wrapper.call(mod.exports, mod.exports, req, mod, logical, path.posix.dirname(logical));
  return mod.exports;
}

function makeReq(query = {}, cookieSid = '') {
  return {
    method: 'GET',
    url: '/login',
    path: '/login',
    query,
    body: query,
    cookies: cookieSid ? { sid: cookieSid } : {},
    headers: {},
    user: null,
    get() { return undefined; },
  };
}
function makeRes() {
  return {
    statusCode: 200,
    headers: {},
    status(c) { this.statusCode = c; return this; },
    type() { return this; },
    send() { return this; },
    json() { return this; },
    redirect() { return this; },
    cookie(k, v) { this.headers[k] = v; return this; },
    clearCookie() { return this; },
    sendFile() { return this; },
    render() { return this; },
    setHeader(k, v) { this.headers[k] = v; return this; },
  };
}
async function main() {
  const auth = loadAny('/snapshot/chal/src/auth.js');
  for (const fn of Object.values(auth)) {
    if (typeof fn !== 'function') continue;
    for (const args of [
      [makeReq(), makeRes(), () => {}],
      [{ id: 1, username: 'whale', role: 'admin' }, makeRes()],
      [makeReq({}, 'bad'), makeRes()],
    ]) {
      try {
        const ret = fn(...args);
        if (ret && typeof ret.then === 'function') await ret;
      } catch (_) {}
    }
  }
  let serverError = null;
  try {
    loadAny('/snapshot/chal/src/server.js');
    for (const r of routes) {
      for (const fn of r.args.filter((x) => typeof x === 'function')) {
        try {
          const ret = fn(makeReq({ username: 'reader', password: 'pw' }), makeRes(), () => {});
          if (ret && typeof ret.then === 'function') await ret;
        } catch (_) {}
      }
    }
  } catch (e) {
    serverError = String(e && e.stack || e);
  }
  console.error(JSON.stringify({ routeCount: routes.length, authExports: Object.keys(auth), serverError }));
}
main().catch((e) => { console.error(e && e.stack || e); process.exit(1); });
