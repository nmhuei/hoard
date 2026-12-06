const fs = require('fs');
const Module = require('module');
const LOG = process.env.WHCMS_PP_HOOK_LOG || '/tmp/whcms-pp-hook.log';

function safe(v, max = 900) {
  try {
    if (typeof v === 'string') return v.length > max ? v.slice(0, max) + '...' : v;
    if (typeof v === 'function') return `[Function ${v.name || '<anon>'}]`;
    const j = JSON.stringify(v, (k, val) => typeof val === 'bigint' ? `${val}n` : val);
    return j && j.length > max ? j.slice(0, max) + '...' : j;
  } catch (e) {
    return String(v);
  }
}

function log(...args) {
  try {
    fs.appendFileSync(LOG, args.map(x => safe(x)).join(' ') + '\n');
  } catch (e) {}
}

function hasPollutionShape(v, depth = 0) {
  if (!v || typeof v !== 'object' || depth > 5) return false;
  for (const k of Object.keys(v)) {
    if (k === '__proto__' || k === 'constructor' || k === 'prototype') return true;
    if (hasPollutionShape(v[k], depth + 1)) return true;
  }
  return false;
}

function protoState() {
  return {
    role: ({}).role,
    username: ({}).username,
    authenticated: ({}).authenticated,
    isAdmin: ({}).isAdmin,
    shell: ({}).shell,
    env: ({}).env,
    nodeOptions: ({}).NODE_OPTIONS,
  };
}

function descObject(v) {
  if (!v || typeof v !== 'object') return {type: typeof v};
  let proto = Object.getPrototypeOf(v);
  return {
    type: Object.prototype.toString.call(v),
    ownKeys: Object.keys(v).slice(0, 30),
    ownRole: Object.prototype.hasOwnProperty.call(v, 'role') ? v.role : undefined,
    role: v.role,
    username: v.username,
    authenticated: v.authenticated,
    isAdmin: v.isAdmin,
    protoOwnKeys: proto && typeof proto === 'object' ? Object.keys(proto).slice(0, 30) : null,
    protoRole: proto && typeof proto === 'object' ? proto.role : undefined,
  };
}

log('PP_HOOK_LOADED', process.argv.join(' '), 'pid', process.pid, 'proto', protoState());

const origJsonParse = JSON.parse;
JSON.parse = function patchedJSONParse(text, reviver) {
  const out = origJsonParse.apply(this, arguments);
  if (typeof text === 'string' && (text.includes('__proto__') || text.includes('constructor') || text.includes('prototype'))) {
    log('JSON_PARSE_POLLUTION_TEXT', text.slice(0, 1200), 'out', descObject(out), 'proto', protoState());
  }
  return out;
};

const origAssign = Object.assign;
Object.assign = function patchedAssign(target, ...sources) {
  const watch = hasPollutionShape(target) || sources.some(s => hasPollutionShape(s));
  if (watch) log('OBJECT_ASSIGN_BEFORE', 'target', descObject(target), 'sources', sources.map(descObject), 'proto', protoState());
  const out = origAssign.apply(this, arguments);
  if (watch) log('OBJECT_ASSIGN_AFTER', 'out', descObject(out), 'target', descObject(target), 'proto', protoState());
  return out;
};

const origDefineProperty = Object.defineProperty;
Object.defineProperty = function patchedDefineProperty(obj, prop, descriptor) {
  if (prop === '__proto__' || prop === 'constructor' || prop === 'prototype' || hasPollutionShape(descriptor)) {
    log('DEFINE_PROPERTY', String(prop), 'obj', descObject(obj), 'desc', descriptor, 'proto', protoState());
  }
  return origDefineProperty.apply(this, arguments);
};

const origSetPrototypeOf = Object.setPrototypeOf;
Object.setPrototypeOf = function patchedSetPrototypeOf(obj, proto) {
  if (hasPollutionShape(proto) || (proto && typeof proto === 'object' && (proto.role || proto.username || proto.authenticated || proto.isAdmin))) {
    log('SET_PROTOTYPE_OF', 'obj', descObject(obj), 'protoArg', descObject(proto), 'globalProto', protoState());
  }
  return origSetPrototypeOf.apply(this, arguments);
};

const origLoad = Module._load;

function wrapMiddlewareFactory(name, fn) {
  return function(...args) {
    log('MIDDLEWARE_FACTORY', name, args, 'proto', protoState());
    const mw = fn.apply(this, args);
    return function(req, res, next) {
      log('MIDDLEWARE_ENTER', name, req.method, req.url, 'ct', req.headers && req.headers['content-type'], 'query', descObject(req.query), 'proto', protoState());
      return mw.call(this, req, res, function(err) {
        if (req && req.body && hasPollutionShape(req.body)) {
          log('REQ_BODY_POLLUTION', name, req.method, req.url, 'query', req.query, 'body', req.body, 'bodyDesc', descObject(req.body), 'proto', protoState());
        } else {
          log('REQ_BODY_AFTER', name, req.method, req.url, 'query', descObject(req && req.query), 'bodyDesc', descObject(req && req.body), 'proto', protoState());
        }
        if (err) log('MIDDLEWARE_ERR', name, err && (err.stack || err.message || String(err)));
        return next(err);
      });
    };
  };
}

function wrapExpress(exp) {
  if (!exp || exp.__pp_hooked) return exp;
  function wrappedExpress(...args) {
    const app = exp.apply(this, args);
    for (const meth of ['use', 'get', 'post', 'all']) {
      if (typeof app[meth] !== 'function') continue;
      const orig = app[meth];
      app[meth] = function(...rargs) {
        log('EXPRESS_ROUTE', meth, rargs.map(a => typeof a === 'function' ? `[fn ${a.name || '<anon>'}]` : safe(a, 300)).join(' | '), 'proto', protoState());
        return orig.apply(this, rargs);
      };
    }
    return app;
  }
  Object.setPrototypeOf(wrappedExpress, Object.getPrototypeOf(exp));
  Object.assign(wrappedExpress, exp);
  if (typeof wrappedExpress.json === 'function') wrappedExpress.json = wrapMiddlewareFactory('express.json', wrappedExpress.json);
  if (typeof wrappedExpress.urlencoded === 'function') wrappedExpress.urlencoded = wrapMiddlewareFactory('express.urlencoded', wrappedExpress.urlencoded);
  wrappedExpress.__pp_hooked = true;
  return wrappedExpress;
}

function wrapBodyParser(bp) {
  if (!bp || bp.__pp_hooked) return bp;
  for (const k of ['json', 'urlencoded', 'raw', 'text']) {
    if (typeof bp[k] === 'function') bp[k] = wrapMiddlewareFactory(`body-parser.${k}`, bp[k]);
  }
  bp.__pp_hooked = true;
  return bp;
}

function wrapChildProcess(cp) {
  if (!cp || cp.__pp_hooked) return cp;
  for (const k of ['spawn', 'exec', 'execFile', 'fork']) {
    if (typeof cp[k] !== 'function') continue;
    const orig = cp[k];
    cp[k] = function(...args) {
      log('CHILD_PROCESS', k, args.map(a => descObject(a)), 'raw', args, 'proto', protoState());
      return orig.apply(this, args);
    };
  }
  cp.__pp_hooked = true;
  return cp;
}

function wrapMulter(mod) {
  if (!mod || mod.__pp_hooked) return mod;
  function wrapInstance(inst) {
    if (!inst || inst.__pp_instance_hooked) return inst;
    for (const k of ['single', 'array', 'fields', 'none', 'any']) {
      if (typeof inst[k] !== 'function') continue;
      const orig = inst[k];
      inst[k] = function(...args) {
        log('MULTER_METHOD', k, args, 'proto', protoState());
        const mw = orig.apply(this, args);
        return function(req, res, next) {
          log('MULTER_ENTER', k, req.method, req.url, 'bodyBefore', descObject(req.body), 'proto', protoState());
          return mw.call(this, req, res, function(err) {
            if (req && req.body && hasPollutionShape(req.body)) {
              log('MULTER_BODY_POLLUTION', k, req.method, req.url, 'body', req.body, 'bodyDesc', descObject(req.body), 'proto', protoState());
            } else {
              log('MULTER_AFTER', k, req.method, req.url, 'bodyDesc', descObject(req && req.body), 'fileDesc', descObject(req && req.file), 'proto', protoState());
            }
            return next(err);
          });
        };
      };
    }
    inst.__pp_instance_hooked = true;
    return inst;
  }
  function wrappedMulter(...args) {
    log('MULTER_FACTORY', args, 'proto', protoState());
    return wrapInstance(mod.apply(this, args));
  }
  Object.setPrototypeOf(wrappedMulter, Object.getPrototypeOf(mod));
  Object.assign(wrappedMulter, mod);
  mod.__pp_hooked = true;
  return wrappedMulter;
}

Module._load = function patchedLoad(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    if (request === 'express') return wrapExpress(exp);
    if (request === 'body-parser') return wrapBodyParser(exp);
    if (request === 'child_process' || request === 'node:child_process') return wrapChildProcess(exp);
    if (request === 'multer') return wrapMulter(exp);
    if (['cookie-parser', 'multer', 'http', 'ws', 'net'].includes(request) || String(request).includes('/src/')) {
      log('LOAD', request, 'from', parent && parent.filename, 'proto', protoState());
    }
  } catch (e) {
    log('LOAD_HOOK_ERR', request, e && (e.stack || e.message || String(e)));
  }
  return exp;
};
