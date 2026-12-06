const fs = require('fs');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const outDir = path.join(attempt, 'login_handler_semantic_trace');
fs.mkdirSync(outDir, { recursive: true });

const extractRoot = path.join(prevAttempt, 'pkg_vfs_extract_all', 'whcms-web');
const manifest = JSON.parse(fs.readFileSync(path.join(extractRoot, 'manifest.json'), 'utf8'));
const byPathType = new Map();
const pathSet = new Set();
for (const row of manifest.files) {
  pathSet.add(row.path);
  byPathType.set(`${row.path}|${row.type}`, row);
}

const moduleCache = new Map();
const routeLog = [];
const requireLog = [];
let currentRow = null;
let currentDbError = null;

function outfilePath(row) {
  return path.isAbsolute(row.outfile) ? row.outfile : path.join(challenge, row.outfile);
}

function hasJs(p) { return byPathType.has(`${p}|0`); }
function hasJson(p) { return byPathType.has(`${p}|1`); }
function readJson(p) {
  const text = fs.readFileSync(outfilePath(byPathType.get(`${p}|1`)), 'utf8');
  try {
    return JSON.parse(text);
  } catch (_) {
    return text;
  }
}

function resolveAsFileOrDir(base) {
  for (const c of [base, `${base}.js`, `${base}.json`]) {
    if (hasJs(c) || hasJson(c)) return c;
  }
  if (pathSet.has(base) || byPathType.has(`${base}|2`) || byPathType.has(`${base}|3`)) {
    const pkgPath = `${base}/package.json`;
    if (hasJson(pkgPath)) {
      const pkg = readJson(pkgPath);
      if (pkg.main) {
        const r = resolveAsFileOrDir(path.posix.normalize(`${base}/${pkg.main}`));
        if (r) return r;
      }
    }
    for (const idx of [`${base}/index.js`, `${base}/index.json`]) {
      if (hasJs(idx) || hasJson(idx)) return idx;
    }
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
  if (request.startsWith('./') || request.startsWith('../')) {
    return resolveAsFileOrDir(path.posix.normalize(path.posix.join(path.posix.dirname(parent), request)));
  }
  if (request.startsWith('/snapshot/')) return resolveAsFileOrDir(request) || request;
  return resolvePackage(request, parent) || request;
}

function sha256Hex(x) {
  return crypto.createHash('sha256').update(String(x)).digest('hex');
}

const dbLog = [];
const dbStub = {
  openDb() {
    dbLog.push({ op: 'openDb' });
    return dbStub;
  },
  async get(...args) {
    const [sql, params] = args[0] === dbStub ? args.slice(1) : args;
    dbLog.push({ op: 'get', sql: String(sql), params });
    if (currentDbError) throw currentDbError;
    return currentRow;
  },
  async all(...args) {
    const [sql, params] = args[0] === dbStub ? args.slice(1) : args;
    dbLog.push({ op: 'all', sql: String(sql), params });
    return [];
  },
  async run(...args) {
    const [sql, params] = args[0] === dbStub ? args.slice(1) : args;
    dbLog.push({ op: 'run', sql: String(sql), params });
    return { lastID: 1, changes: 1 };
  },
};
dbStub.getAsync = dbStub.get;
dbStub.allAsync = dbStub.all;
dbStub.runAsync = dbStub.run;

const fsLog = [];
const fakeFs = new Proxy(Object.create(fs), {
  get(target, prop) {
    if (prop === 'readFileSync') return (file, enc) => {
      fsLog.push({ op: 'readFileSync', file: String(file), enc: enc || null });
      if (String(file).includes('/views/login.html')) return enc ? '<form>LOGIN</form>' : Buffer.from('<form>LOGIN</form>');
      if (String(file).includes('signer_secret')) return enc ? 'dummysecret\n' : Buffer.from('dummysecret\n');
      if (String(file).includes('uov_public.bin')) return enc ? 'WHUOV10' : Buffer.from('WHUOV10');
      return fs.readFileSync(file, enc);
    };
    if (prop === 'existsSync') return () => true;
    if (prop === 'mkdirSync') return () => undefined;
    if (prop === 'readdirSync') return () => [];
    if (prop === 'statSync') return () => ({ isFile: () => true, isDirectory: () => false, size: 1 });
    if (prop in target) return target[prop];
    return undefined;
  },
});

function fakeServer() {
  return { on() { return this; }, listen() { return this; }, close() { return this; } };
}

function wrapExpress(realExpress) {
  function wrappedExpress(...args) {
    const app = realExpress(...args);
    for (const method of ['use', 'get', 'post', 'all']) {
      const orig = app[method].bind(app);
      app[method] = (...a) => {
        routeLog.push({ method, path: typeof a[0] === 'string' ? a[0] : null, rawArgs: a });
        return orig(...a);
      };
    }
    app.listen = () => fakeServer();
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
  if (resolved === 'http') return Object.assign({}, require('http'), { createServer: fakeServer });
  if (resolved === 'net') return Object.assign({}, require('net'), { createServer: fakeServer, connect: fakeServer, createConnection: fakeServer });
  if (['crypto', 'path', 'url', 'querystring', 'events', 'buffer', 'stream', 'util', 'os', 'zlib', 'assert', 'tty', 'string_decoder'].includes(resolved)) return require(resolved);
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
  if (!hasJs(logical)) throw new Error(`cannot resolve ${logical}`);
  const module = { exports: {}, filename: logical };
  moduleCache.set(logical, module);
  const row = byPathType.get(`${logical}|0`);
  const cachedData = fs.readFileSync(outfilePath(row));
  const script = new vm.Script(undefined, { filename: logical, cachedData, sourceless: true });
  if (script.cachedDataRejected) throw new Error(`cached data rejected ${logical}`);
  const wrapper = script.runInThisContext({ filename: logical });
  const req = (request) => requireFrom(logical, request);
  wrapper.call(module.exports, module.exports, req, module, logical, path.posix.dirname(logical));
  return module.exports;
}

function makeReq(body, cookies = {}) {
  return {
    method: 'GET',
    url: '/login',
    path: '/login',
    headers: {},
    body: {},
    query: body,
    cookies,
    get(name) { return this.headers[String(name).toLowerCase()]; },
  };
}

function makeRes() {
  const events = [];
  const res = {
    statusCode: 200,
    headers: {},
    events,
    status(code) { this.statusCode = code; events.push(['status', code]); return this; },
    setHeader(k, v) { this.headers[k.toLowerCase()] = v; events.push(['setHeader', k, v]); return this; },
    getHeader(k) { return this.headers[String(k).toLowerCase()]; },
    cookie(name, value, opts) { events.push(['cookie', name, value, opts]); this.headers['set-cookie'] = `${name}=${value}`; return this; },
    clearCookie(name, opts) { events.push(['clearCookie', name, opts]); return this; },
    redirect(codeOrUrl, maybeUrl) { const url = maybeUrl || codeOrUrl; events.push(['redirect', url]); this.statusCode = typeof codeOrUrl === 'number' ? codeOrUrl : 302; return this; },
    send(body) { events.push(['send', String(body).slice(0, 120)]); return this; },
    json(obj) { events.push(['json', obj]); return this; },
    end(body) { events.push(['end', body ? String(body).slice(0, 120) : '']); return this; },
    render(view, locals) { events.push(['render', view, locals]); return this; },
    type(value) { events.push(['type', value]); return this; },
    sendFile(file, opts, cb) {
      events.push(['sendFile', String(file), opts || null]);
      if (typeof opts === 'function') opts();
      if (typeof cb === 'function') cb();
      return this;
    },
  };
  return res;
}

async function runHandler(handler, label, row, body) {
  currentRow = row;
  currentDbError = null;
  const beforeDb = dbLog.length;
  const beforeFs = fsLog.length;
  const req = makeReq(body);
  const res = makeRes();
  const nextEvents = [];
  try {
    const ret = handler(req, res, (err) => nextEvents.push(err ? String(err.stack || err) : 'next'));
    if (ret && typeof ret.then === 'function') await ret;
  } catch (e) {
    nextEvents.push(`throw:${String(e.stack || e)}`);
  }
  return {
    label,
    row,
    body,
    statusCode: res.statusCode,
    headers: res.headers,
    events: res.events,
    nextEvents,
    dbLog: dbLog.slice(beforeDb),
    fsLog: fsLog.slice(beforeFs),
  };
}

async function main() {
  loadAny('/snapshot/chal/src/server.js');
  const loginRoute = routeLog.find((r) => r.method === 'get' && r.path === '/login');
  if (!loginRoute) {
    const failure = {
      error: 'GET /login not registered',
      routeLog: routeLog.map((r) => ({ method: r.method, path: r.path, argc: r.rawArgs.length })),
      requireLog,
    };
    fs.writeFileSync(path.join(outDir, 'failure.json'), JSON.stringify(failure, null, 2) + '\n');
    throw new Error('GET /login not registered');
  }
  const handlers = loginRoute.rawArgs.slice(1).filter((x) => typeof x === 'function');
  const handler = handlers[handlers.length - 1];

  const rows = {
    nullRow: null,
    validReader: { id: 2, username: 'reader', role: 'member', password_hash: sha256Hex('pw') },
    adminValidHash: { id: 1, username: 'whale', role: 'admin', password_hash: sha256Hex('pw') },
    missingHash: { id: 3, username: 'ghost', role: 'admin' },
    emptyHash: { id: 4, username: 'empty', role: 'admin', password_hash: '' },
    undefinedRole: { id: 5, username: 'reader', password_hash: sha256Hex('pw') },
    objectHash: { id: 6, username: 'obj', role: 'admin', password_hash: { toString: () => sha256Hex('pw') } },
  };
  const bodies = {
    correct: { username: 'reader', password: 'pw' },
    wrong: { username: 'reader', password: 'wrong' },
    missingPassword: { username: 'reader' },
    emptyPassword: { username: 'reader', password: '' },
    arrayPassword: { username: 'reader', password: ['pw'] },
    objectPassword: { username: 'reader', password: { value: 'pw' } },
    adminRoleParam: { username: 'reader', password: 'pw', role: 'admin' },
    missingUsername: { password: 'pw' },
  };

  const tests = [];
  tests.push(['nullRow_correct', rows.nullRow, bodies.correct]);
  tests.push(['validReader_correct', rows.validReader, bodies.correct]);
  tests.push(['validReader_wrong', rows.validReader, bodies.wrong]);
  tests.push(['validReader_missingPassword', rows.validReader, bodies.missingPassword]);
  tests.push(['validReader_arrayPassword', rows.validReader, bodies.arrayPassword]);
  tests.push(['validReader_objectPassword', rows.validReader, bodies.objectPassword]);
  tests.push(['validReader_adminRoleParam', rows.validReader, bodies.adminRoleParam]);
  tests.push(['adminValidHash_correct', rows.adminValidHash, { username: 'whale', password: 'pw' }]);
  tests.push(['missingHash_correct', rows.missingHash, { username: 'ghost', password: 'pw' }]);
  tests.push(['emptyHash_emptyPassword', rows.emptyHash, { username: 'empty', password: '' }]);
  tests.push(['undefinedRole_correct', rows.undefinedRole, bodies.correct]);
  tests.push(['objectHash_correct', rows.objectHash, { username: 'obj', password: 'pw' }]);
  tests.push(['missingUsername_nullRow', rows.nullRow, bodies.missingUsername]);

  const results = [];
  for (const [label, row, body] of tests) {
    results.push(await runHandler(handler, label, row, body));
  }

  const routeProbe = [];
  for (let i = 0; i < routeLog.length; i++) {
    const r = routeLog[i];
    const fns = r.rawArgs.filter((x) => typeof x === 'function');
    if (!fns.length) continue;
    currentRow = rows.validReader;
    const req = makeReq(bodies.correct);
    const res = makeRes();
    try {
      const ret = fns[fns.length - 1](req, res, () => res.events.push(['next']));
      if (ret && typeof ret.then === 'function') await ret;
    } catch (e) {
      res.events.push(['throw', String(e.stack || e).split('\n')[0]]);
    }
    routeProbe.push({
      index: i,
      method: r.method,
      path: r.path,
      fnNames: fns.map((fn) => fn.name || '<anon>'),
      fnLengths: fns.map((fn) => fn.length),
      fnStrings: fns.map((fn) => Function.prototype.toString.call(fn).slice(0, 160)),
      events: res.events,
    });
  }

  const summary = {
    routeCount: routeLog.length,
    postLoginArgs: loginRoute.rawArgs.map((a) => typeof a === 'function' ? `[fn ${a.name || '<anon>'}/${a.length}] ${Function.prototype.toString.call(a).slice(0, 80)}` : String(a)),
    accepted: results.filter((r) => r.events.some((e) => e[0] === 'cookie' || (e[0] === 'redirect' && String(e[1]).includes('dashboard')))).map((r) => ({
      label: r.label,
      statusCode: r.statusCode,
      events: r.events,
      dbLog: r.dbLog,
    })),
    allStatuses: Object.fromEntries(results.map((r) => [r.label, { statusCode: r.statusCode, events: r.events.map((e) => e[0] === 'send' ? ['send'] : e) }])),
    routeProbe,
  };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ summary, routeLog: routeLog.map((r) => ({ method: r.method, path: r.path, argc: r.rawArgs.length })), requireLog, results }, null, 2) + '\n');
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
}

main().catch((e) => {
  console.error(e && e.stack || e);
  process.exit(1);
});
