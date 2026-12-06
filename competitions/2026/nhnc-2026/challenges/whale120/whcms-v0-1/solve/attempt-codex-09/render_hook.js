const fs = require('fs');
const Module = require('module');

const logPath = process.env.WHCMS_RENDER_HOOK_LOG || '/app/logs/render_hook_log.jsonl';

function safe(value) {
  try {
    if (Buffer.isBuffer(value)) return `[Buffer ${value.length}]`;
    const s = typeof value === 'string' ? value : JSON.stringify(value);
    return String(s).slice(0, 500);
  } catch (e) {
    return String(value).slice(0, 500);
  }
}

function log(event, data) {
  try {
    fs.appendFileSync(logPath, JSON.stringify({ event, ...data }) + '\n');
  } catch (e) {}
}

const origEval = global.eval;
global.eval = function hookedEval(src) {
  log('eval', { src: safe(src), stack: new Error().stack });
  return origEval.apply(this, arguments);
};

const OrigFunction = global.Function;
function HookedFunction(...args) {
  log('Function', { args: args.map(safe), stack: new Error().stack });
  return OrigFunction.apply(this, args);
}
HookedFunction.prototype = OrigFunction.prototype;
global.Function = HookedFunction;

const origLoad = Module._load;
Module._load = function hookedLoad(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  if (request === 'vm') {
    try {
      if (!exp.__whcmsHooked) {
        const OrigScript = exp.Script;
        exp.Script = function HookedScript(code, opts) {
          log('vm.Script', { code: safe(code), filename: opts && opts.filename, stack: new Error().stack });
          return new OrigScript(code, opts);
        };
        exp.Script.prototype = OrigScript.prototype;
        for (const name of ['runInThisContext', 'runInNewContext', 'runInContext', 'compileFunction']) {
          if (typeof exp[name] !== 'function') continue;
          const orig = exp[name];
          exp[name] = function hookedVmCall(code, ...rest) {
            log(`vm.${name}`, { code: safe(code), stack: new Error().stack });
            return orig.apply(this, [code, ...rest]);
          };
        }
        Object.defineProperty(exp, '__whcmsHooked', { value: true });
      }
    } catch (e) {
      log('hook_error', { where: 'vm', error: String(e && e.stack || e) });
    }
  }
  if (request === 'escape-html' || String(request).includes('escape-html')) {
    if (typeof exp === 'function' && !exp.__whcmsHookedEscape) {
      const wrapped = function hookedEscapeHtml(input) {
        const out = exp.apply(this, arguments);
        log('escape-html', { input: safe(input), output: safe(out), stack: new Error().stack });
        return out;
      };
      Object.defineProperty(wrapped, '__whcmsHookedEscape', { value: true });
      return wrapped;
    }
  }
  return exp;
};

log('hook_loaded', { pid: process.pid });
