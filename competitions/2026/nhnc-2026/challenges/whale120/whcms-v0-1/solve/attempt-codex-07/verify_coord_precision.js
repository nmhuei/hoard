const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const runtime = path.join(attempt, 'docker_real_login_session_probe');
const outDir = path.join(attempt, 'verify_coord_precision');
fs.mkdirSync(outDir, { recursive: true });

const manifest = JSON.parse(fs.readFileSync(path.join(prevAttempt, 'bytecode_inputs_complete', 'whcms-web', 'manifest.json'), 'utf8'));
const rows = new Map(manifest.map((r) => [r.logical, r]));
const cache = new Map();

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
  if (!logical.startsWith('/snapshot/')) return require(logical);
  if (cache.has(logical)) return cache.get(logical).exports;
  const row = rows.get(logical);
  if (!row) throw new Error(`no cached blob for ${logical}`);
  const module = { exports: {}, filename: logical };
  cache.set(logical, module);
  const cd = fs.readFileSync(path.join(prevAttempt, row.output));
  const script = new vm.Script(undefined, { filename: logical, cachedData: cd, sourceless: true });
  if (script.cachedDataRejected) throw new Error(`cached data rejected: ${logical}`);
  const wrapper = script.runInThisContext({ filename: logical });
  const req = (request) => {
    const resolved = localResolve(request, logical);
    if (resolved.startsWith('/snapshot/chal/src/')) return loadModule(resolved);
    if (['crypto', 'fs', 'path', 'buffer', 'stream', 'util'].includes(resolved)) return require(resolved);
    return {};
  };
  wrapper.call(module.exports, module.exports, req, module, logical, path.posix.dirname(logical));
  return module.exports;
}

function shortRet(x) {
  if (!x) return x;
  return { username: x.username, role: x.role, exp: x.exp };
}

function splitToken(tok) {
  const i = tok.indexOf('.');
  return [tok.slice(0, i), tok.slice(i + 1)];
}

const token = loadModule('/snapshot/chal/src/token.js');
const key = JSON.parse(fs.readFileSync(path.join(runtime, 'run', 'uov_private.json'), 'utf8'));
const pubPath = path.join(runtime, 'config', 'uov_public.bin');
const future = Math.floor(Date.now() / 1000) + 86400;
const adminToken = token.issueToken(key, 'whale', 'admin', future);
const [left, sig] = splitToken(adminToken);

function verifySig(hex) {
  try {
    const ret = token.verifyToken(pubPath, `${left}.${hex}`);
    return { accepted: !!ret, ret: shortRet(ret) };
  } catch (e) {
    return { accepted: false, error: (e && e.message) || String(e) };
  }
}

const trials = [];
for (let coord = 0; coord < sig.length / 2; coord++) {
  const oldByte = parseInt(sig.slice(coord * 2, coord * 2 + 2), 16);
  const values = new Set([oldByte, 0, 1, 2, 249, 250, 251, 252, 255, (oldByte + 1) % 251, (oldByte + 250) % 251]);
  for (const val of values) {
    const byte = val & 0xff;
    const mutated = sig.slice(0, coord * 2) + byte.toString(16).padStart(2, '0') + sig.slice(coord * 2 + 2);
    trials.push({ coord, oldByte, val, byte, noOp: byte === oldByte, ...verifySig(mutated) });
  }
}

const shapeTrials = [];
for (const bad of ['', sig.slice(0, 78), sig + '00', '00'.repeat(40), 'fb'.repeat(40), 'ff'.repeat(40), sig.replace(/../g, 'fb')]) {
  shapeTrials.push({ sigLen: bad.length, head: bad.slice(0, 20), ...verifySig(bad) });
}

const acceptedMutations = trials.filter((t) => t.accepted && !t.noOp);
const acceptedNoOps = trials.filter((t) => t.accepted && t.noOp);
const summary = {
  adminPayload: Buffer.from(left, 'base64url').toString('utf8'),
  signatureLength: sig.length,
  coordinateCount: sig.length / 2,
  trialCount: trials.length,
  acceptedMutations,
  acceptedNoOps,
  shapeAccepted: shapeTrials.filter((t) => t.accepted),
};
fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ sig, trials, shapeTrials }, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
