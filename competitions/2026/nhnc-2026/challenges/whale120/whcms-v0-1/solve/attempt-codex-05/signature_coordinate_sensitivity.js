const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const blobSet = 'whcms-web';
const outDir = path.join(attempt, 'signature_coordinate_sensitivity');
fs.mkdirSync(outDir, { recursive: true });

const manifest = JSON.parse(fs.readFileSync(path.join(prevAttempt, 'bytecode_inputs_complete', blobSet, 'manifest.json'), 'utf8'));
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

function splitToken(tok) {
  const i = tok.lastIndexOf('.');
  return [tok.slice(0, i), tok.slice(i + 1)];
}

function verify(tokenMod, pubPath, wire) {
  try {
    const ret = tokenMod.verifyToken(pubPath, wire);
    return ret || null;
  } catch (e) {
    return { error: e.message || String(e) };
  }
}

const token = loadModule('/snapshot/chal/src/token.js');
const key = JSON.parse(fs.readFileSync(path.join(challenge, 'solve', 'attempt-codex-03', 'docker_runtime_samples', 'run-0', 'run', 'uov_private.json'), 'utf8'));
const pubPath = path.join(challenge, 'solve', 'attempt-codex-03', 'docker_runtime_samples', 'run-0', 'config', 'uov_public.bin');
const future = Math.floor(Date.now() / 1000) + 3600;
const good = token.issueToken(key, 'reader', 'member', future);
const [left, sig] = splitToken(good);

const records = [];
records.push({ label: 'baseline', ret: verify(token, pubPath, good) });

for (let coord = 0; coord < sig.length / 2; coord++) {
  const oldByte = parseInt(sig.slice(coord * 2, coord * 2 + 2), 16);
  for (const delta of [1, 2, 17, 250]) {
    const next = (oldByte + delta) % 251;
    const mutated = sig.slice(0, coord * 2) + next.toString(16).padStart(2, '0') + sig.slice(coord * 2 + 2);
    const ret = verify(token, pubPath, `${left}.${mutated}`);
    records.push({ label: `coord_${coord}_delta_${delta}`, coord, delta, accepted: !!ret && !ret.error, ret });
  }
}

for (const badSig of [
  '',
  sig.slice(0, 2),
  sig.slice(0, 78),
  sig + '00',
  '00'.repeat(40),
  'ff'.repeat(40),
  'gg'.repeat(40),
  sig.slice(0, 20) + 'zz' + sig.slice(22),
]) {
  const ret = verify(token, pubPath, `${left}.${badSig}`);
  records.push({ label: `shape_len_${badSig.length}`, sigHead: badSig.slice(0, 20), accepted: !!ret && !ret.error, ret });
}

const acceptedMutations = records.filter((r) => r.label !== 'baseline' && r.accepted);
const summary = {
  signature_hex_len: sig.length,
  coordinate_count: sig.length / 2,
  mutation_trials: records.filter((r) => r.coord !== undefined).length,
  accepted_mutations: acceptedMutations,
  baseline: records[0].ret,
};

fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ left, sig, records }, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
