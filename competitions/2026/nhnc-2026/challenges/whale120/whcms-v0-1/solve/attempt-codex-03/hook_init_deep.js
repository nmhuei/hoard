const fs = require('fs');
const Module = require('module');
const LOG = process.env.WHCMS_HOOK_LOG || '/tmp/whcms_init_deep.log';

function fmt(v) {
  try {
    if (Buffer.isBuffer(v)) return `Buffer(${v.length}):${v.toString('hex')}`;
    if (typeof v === 'string') return JSON.stringify(v);
    if (typeof v === 'number' || typeof v === 'boolean' || v === null) return String(v);
    return JSON.stringify(v);
  } catch (e) {
    return String(v);
  }
}

function log(...args) {
  try { fs.appendFileSync(LOG, args.map(fmt).join(' ') + '\n'); } catch (e) {}
}

log('HOOK_INIT_DEEP', process.argv.join(' '), 'pid', process.pid);

function wrapFs(mod) {
  if (!mod || mod.__whcms_fs_deep) return mod;
  mod.__whcms_fs_deep = true;
  for (const name of ['writeFileSync', 'appendFileSync', 'readFileSync', 'mkdirSync']) {
    const orig = mod[name];
    if (typeof orig !== 'function') continue;
    mod[name] = function(...args) {
      const path = args[0];
      if (String(path).includes('whcms') || String(path).includes('uov') || String(path).includes('signer') || String(path).includes('sqlite') || String(path).includes('admin-note')) {
        log('FS', name, args.slice(0, 3));
      }
      return orig.apply(this, args);
    };
  }
  return mod;
}

function wrapCrypto(mod) {
  if (!mod || mod.__whcms_crypto_deep) return mod;
  mod.__whcms_crypto_deep = true;
  for (const name of ['randomBytes', 'randomFillSync', 'randomUUID']) {
    const orig = mod[name];
    if (typeof orig !== 'function') continue;
    mod[name] = function(...args) {
      const ret = orig.apply(this, args);
      log('CRYPTO', name, 'args', args, 'ret', ret);
      return ret;
    };
  }
  const createHash = mod.createHash;
  if (typeof createHash === 'function') {
    mod.createHash = function(...args) {
      log('CRYPTO', 'createHash', args);
      return createHash.apply(this, args);
    };
  }
  return mod;
}

wrapFs(fs);
wrapCrypto(require('crypto'));

const origLoad = Module._load;
Module._load = function(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    if (request === 'fs' || request === 'node:fs') return wrapFs(exp);
    if (request === 'crypto' || request === 'node:crypto') return wrapCrypto(exp);
    if (request === 'sqlite3') log('LOAD', request, parent && parent.filename);
    let resolved = '';
    try { resolved = Module._resolveFilename(request, parent, isMain); } catch (e) {}
    if (String(resolved).startsWith('/snapshot/chal/src/')) log('LOADSRC', resolved, Object.keys(exp || {}));
  } catch (e) {
    log('HOOK_ERR', request, e && e.stack || e);
  }
  return exp;
};
