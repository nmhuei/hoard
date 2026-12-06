// Runtime hook for pkg'd whcms-web. Loaded from patched prelude before app bootstrap.
const fs = require('fs');
const path = require('path');
const Module = require('module');
const LOG = process.env.WHCMS_HOOK_LOG || '/tmp/whcms_hook.log';
function s(v, max=600) {
  try {
    if (typeof v === 'string') return v.length > max ? v.slice(0,max)+'…' : v;
    if (typeof v === 'function') return `[fn ${v.name||'<anon>'}] ${Function.prototype.toString.call(v).slice(0,max)}`;
    const j = JSON.stringify(v, (k,val)=> typeof val === 'bigint' ? String(val)+'n' : val);
    return j && j.length > max ? j.slice(0,max)+'…' : j;
  } catch(e) { return String(v); }
}
function log(...args) {
  try { fs.appendFileSync(LOG, args.map(x=>s(x)).join(' ')+'\n'); } catch(e) {}
}
log('HOOK_LOADED', process.argv.join(' '), 'pid', process.pid);

// Log global fetch calls (signer traffic).
if (typeof globalThis.fetch === 'function') {
  const of = globalThis.fetch;
  globalThis.fetch = async function(url, opt) { log('FETCH', url, opt); return of.apply(this, arguments); };
}

const origLoad = Module._load;
function wrapExpress(exp) {
  if (exp && exp.__whcms_hooked) return exp;
  const origExpress = exp;
  function hookApp(app) {
    if (!app || app.__whcms_app_hooked) return app;
    app.__whcms_app_hooked = true;
    for (const meth of ['use','get','post','put','patch','delete','all']) {
      if (typeof app[meth] !== 'function') continue;
      const om = app[meth];
      app[meth] = function(...args) {
        log('EXPRESS_ROUTE', meth, args.map(a => typeof a === 'function' ? s(a,1000) : s(a,1000)).join(' | '));
        return om.apply(this, args);
      };
    }
    return app;
  }
  const wrapped = function(...args) { log('EXPRESS_CREATE'); return hookApp(origExpress.apply(this, args)); };
  try { Object.setPrototypeOf(wrapped, Object.getPrototypeOf(origExpress)); Object.assign(wrapped, origExpress); } catch(e) {}
  wrapped.__whcms_hooked = true;
  return wrapped;
}
function wrapSqlite(mod, req) {
  if (!mod || mod.__whcms_sql_hooked) return mod;
  mod.__whcms_sql_hooked = true;
  log('SQLITE_MODULE', req, Object.keys(mod));
  for (const cname of ['DatabaseSync','StatementSync','Session','Database']) {
    const C = mod[cname];
    if (!C || !C.prototype) continue;
    for (const m of Object.getOwnPropertyNames(C.prototype)) {
      if (!['exec','prepare','get','all','run','iterate'].includes(m)) continue;
      const orig = C.prototype[m];
      if (typeof orig !== 'function') continue;
      C.prototype[m] = function(...args) { log('SQLITE_CALL', cname+'.'+m, args); return orig.apply(this,args); };
    }
  }
  return mod;
}
function wrapMulter(mod, req) {
  if (!mod || mod.__whcms_multer_hooked) return mod;
  mod.__whcms_multer_hooked = true;
  log('MULTER_MODULE', req);
  return mod;
}
Module._load = function(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    if (request === 'express') return wrapExpress(exp);
    if (request === 'node:sqlite' || request === 'sqlite' || request === 'sqlite3') return wrapSqlite(exp, request);
    if (request === 'multer') return wrapMulter(exp, request);
    if (String(request).includes('/src/') || ['cookie-parser','body-parser','multer','ws','http','net','fs','path','crypto'].includes(request)) log('LOAD', request, 'from', parent && parent.filename);
  } catch(e) { log('HOOK_ERR', request, e && e.stack || e); }
  return exp;
};
