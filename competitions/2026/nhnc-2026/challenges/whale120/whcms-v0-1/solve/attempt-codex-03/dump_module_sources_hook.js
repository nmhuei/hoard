const fs = require('fs');
const path = require('path');
const Module = require('module');

const OUT = process.env.WHCMS_DUMP_OUT || '/work/solve/attempt-codex-03/module_dump';
fs.mkdirSync(OUT, { recursive: true });

function safeName(s) {
  return String(s).replace(/^\/snapshot\/chal\/src\//, 'src/').replace(/[^A-Za-z0-9_.-]+/g, '__');
}

function write(name, data) {
  try {
    fs.writeFileSync(path.join(OUT, name), String(data));
  } catch (e) {}
}

function dumpExports(filename, exp) {
  if (!String(filename).startsWith('/snapshot/chal/src/')) return;
  const base = safeName(filename);
  const rows = [];
  rows.push(`filename=${filename}`);
  rows.push(`typeof=${typeof exp}`);
  if (exp && (typeof exp === 'object' || typeof exp === 'function')) {
    rows.push(`keys=${Object.keys(exp).join(',')}`);
    for (const [k, v] of Object.entries(exp)) {
      rows.push(`## export ${k} type=${typeof v}`);
      if (typeof v === 'function') {
        rows.push(Function.prototype.toString.call(v));
      } else {
        try { rows.push(JSON.stringify(v)); } catch (e) { rows.push(String(v)); }
      }
    }
  } else {
    rows.push(String(exp));
  }
  write(`${base}.exports.txt`, rows.join('\n'));
}

const origCompile = Module.prototype._compile;
Module.prototype._compile = function(content, filename) {
  if (String(filename).startsWith('/snapshot/chal/src/')) {
    write(`${safeName(filename)}.compile-source.js`, content);
  }
  return origCompile.apply(this, arguments);
};

const origLoad = Module._load;
Module._load = function(request, parent, isMain) {
  const exp = origLoad.apply(this, arguments);
  try {
    let resolved = '';
    try { resolved = Module._resolveFilename(request, parent, isMain); } catch (e) {}
    if (String(resolved).startsWith('/snapshot/chal/src/')) {
      dumpExports(resolved, exp);
    }
  } catch (e) {
    write('hook-error.txt', (e && e.stack) || e);
  }
  return exp;
};

setTimeout(() => {
  const loaded = Object.keys(require.cache || {}).filter(x => x.startsWith('/snapshot/chal/src/')).sort();
  write('loaded-modules.txt', loaded.join('\n'));
  for (const filename of loaded) {
    try { dumpExports(filename, require.cache[filename].exports); } catch (e) {}
  }
}, 3000);
