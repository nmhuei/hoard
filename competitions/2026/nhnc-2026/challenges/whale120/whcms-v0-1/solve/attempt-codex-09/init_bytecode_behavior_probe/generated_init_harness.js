
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const outDir = attempt;
const manifestPath = path.join(attempt, '..', '..', 'attempt-codex-04', 'bytecode_inputs_complete', 'whcms-init', 'manifest.json');
const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const rows = new Map(manifest.map((r) => [r.logical, r]));
const cache = new Map();
const events = [];

function safe(x) {
  try {
    if (Buffer.isBuffer(x)) return `[Buffer ${x.length} ${x.slice(0, 32).toString('hex')}]`;
    if (typeof x === 'function') return `[fn ${x.name || '<anon>'}]`;
    return JSON.stringify(x);
  } catch (_) {
    return String(x);
  }
}

function record(op, data) {
  events.push(Object.assign({ op }, data || {}));
}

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
  return path.join(attempt, '..', '..', 'attempt-codex-04', row.output);
}

const realCrypto = require('crypto');
const fakeCrypto = new Proxy(realCrypto, {
  get(target, prop) {
    if (prop === 'randomBytes') {
      return (n) => {
        record('crypto.randomBytes', { n });
        return Buffer.alloc(Number(n), 0x41);
      };
    }
    return target[prop];
  },
});

const fakeFs = new Proxy({}, {
  get(_target, prop) {
    if (prop === 'existsSync') return (file) => {
      record('fs.existsSync', { file: String(file), result: false });
      return false;
    };
    if (prop === 'mkdirSync') return (...args) => {
      record('fs.mkdirSync', { args: args.map(safe) });
      return undefined;
    };
    if (prop === 'writeFileSync') return (...args) => {
      record('fs.writeFileSync', {
        file: String(args[0]),
        data: safe(args[1]).slice(0, 800),
        options: args.slice(2).map(safe),
      });
      return undefined;
    };
    if (prop === 'readFileSync') return (...args) => {
      record('fs.readFileSync', { file: String(args[0]), args: args.slice(1).map(safe) });
      return Buffer.from('DUMMY_READ_FILE');
    };
    if (prop === 'appendFileSync') return (...args) => {
      record('fs.appendFileSync', { file: String(args[0]), data: safe(args[1]).slice(0, 800) });
      return undefined;
    };
    if (prop === 'chmodSync' || prop === 'chownSync' || prop === 'renameSync' || prop === 'rmSync') return (...args) => {
      record(`fs.${String(prop)}`, { args: args.map(safe) });
      return undefined;
    };
    if (prop in fs) return fs[prop];
    return undefined;
  },
});

class FakeStatement {
  constructor(sql) { this.sql = sql; record('sqlite.prepare', { sql }); }
  run(...args) { record('sqlite.statement.run', { sql: this.sql, args: args.map(safe) }); const cb = args.find((x) => typeof x === 'function'); if (cb) cb.call({ lastID: 1, changes: 1 }, null); return this; }
  finalize(cb) { record('sqlite.statement.finalize', { sql: this.sql }); if (cb) cb(null); return this; }
}

class FakeDatabase {
  constructor(file) { this.file = file; record('sqlite.Database', { file: String(file) }); }
  serialize(fn) { record('sqlite.serialize', {}); if (fn) fn(); return this; }
  run(...args) { record('sqlite.run', { sql: String(args[0]), args: args.slice(1).map(safe) }); const cb = args.find((x) => typeof x === 'function'); if (cb) cb.call({ lastID: 1, changes: 1 }, null); return this; }
  exec(...args) { record('sqlite.exec', { sql: String(args[0]), args: args.slice(1).map(safe) }); const cb = args.find((x) => typeof x === 'function'); if (cb) cb(null); return this; }
  get(...args) { record('sqlite.get', { sql: String(args[0]), args: args.slice(1).map(safe) }); const cb = args.find((x) => typeof x === 'function'); if (cb) cb(null, null); return this; }
  all(...args) { record('sqlite.all', { sql: String(args[0]), args: args.slice(1).map(safe) }); const cb = args.find((x) => typeof x === 'function'); if (cb) cb(null, []); return this; }
  prepare(sql) { return new FakeStatement(String(sql)); }
  close(cb) { record('sqlite.close', { file: this.file }); if (cb) cb(null); return this; }
}

const fakeSqlite3 = { Database: FakeDatabase, verbose: () => fakeSqlite3 };
const fakeUov = {
  Q: 251,
  OIL: 16,
  VINEGAR: 24,
  N: 40,
  QUAD_COUNT: 16,
  generateKeyPair: () => {
    record('uov.generateKeyPair', {});
    return {
      publicKey: Buffer.from('FAKE_PUBLIC'),
      privateKey: { version: 'fake-private', data: 'FAKE_PRIVATE' },
    };
  },
  writePublicKey: (file, key) => {
    record('uov.writePublicKey', { file: String(file), key: safe(key) });
  },
  sign: () => Buffer.alloc(40, 7),
  verify: () => true,
  signatureToHex: (sig) => Buffer.from(sig).toString('hex'),
  signatureFromHex: (hex) => Buffer.from(hex, 'hex'),
  hashToField: () => [],
  readPublicKey: () => Buffer.from('FAKE_PUBLIC'),
};

function loadModule(logical) {
  logical = localResolve(logical, '/snapshot/chal/src/__root.js');
  if (!logical.startsWith('/snapshot/')) return require(logical);
  if (cache.has(logical)) return cache.get(logical).exports;
  const module = { exports: {}, filename: logical, loadError: null };
  cache.set(logical, module);
  const cd = fs.readFileSync(blobPath(logical));
  const script = new vm.Script(undefined, { filename: logical, cachedData: cd, sourceless: true, displayErrors: true });
  if (script.cachedDataRejected) throw new Error('cached rejected: ' + logical);
  const wrapper = script.runInThisContext({ filename: logical, displayErrors: true });
  const req = (request) => {
    const resolved = localResolve(request, logical);
    record('require', { from: logical, request, resolved });
    if (resolved === 'fs') return fakeFs;
    if (resolved === 'crypto') return fakeCrypto;
    if (resolved === 'path') return require('path');
    if (resolved === 'sqlite3') return fakeSqlite3;
    if (resolved === '/snapshot/chal/src/crypto/uov.js') return fakeUov;
    if (resolved.startsWith('/snapshot/chal/src/')) return loadModule(resolved);
    return require(resolved);
  };
  try {
    wrapper.call(module.exports, module.exports, req, module, logical, path.posix.dirname(logical));
  } catch (e) {
    module.loadError = e && (e.stack || e.message) || String(e);
    record('module.error', { logical, error: module.loadError });
  }
  return module.exports;
}

const originalExit = process.exit;
process.exit = (code) => {
  record('process.exit', { code });
  throw new Error('process.exit ' + code);
};

const originalConsole = { log: console.log, error: console.error, warn: console.warn };
for (const level of ['log', 'error', 'warn']) {
  console[level] = (...args) => {
    record('console.' + level, { args: args.map(safe) });
    originalConsole[level](...args);
  };
}

loadModule('/snapshot/chal/src/init.js');

setTimeout(() => {
  const modules = Array.from(cache.entries()).map(([logical, mod]) => ({
    logical,
    exportKeys: Object.keys(mod.exports || {}),
    exportTypes: Object.fromEntries(Object.entries(mod.exports || {}).map(([k, v]) => [k, typeof v])),
    loadError: mod.loadError,
  }));

  const report = { modules, events };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify({
    modules,
    eventCount: events.length,
    interestingEvents: events.filter((e) => /flag|secret|uov|random|insert|post|user|write/i.test(JSON.stringify(e))).slice(0, 120),
  }, null, 2));

  process.exit = originalExit;
}, 1000);
