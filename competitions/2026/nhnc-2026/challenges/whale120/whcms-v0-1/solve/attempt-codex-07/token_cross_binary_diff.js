const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const outDir = path.join(attempt, 'token_cross_binary_diff');
fs.mkdirSync(outDir, { recursive: true });

function makeLoader(blobSet) {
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
    if (!row) throw new Error(`${blobSet}: no cached blob for ${logical}`);
    const module = { exports: {}, filename: logical };
    cache.set(logical, module);
    const cd = fs.readFileSync(path.join(prevAttempt, row.output));
    const script = new vm.Script(undefined, { filename: `${blobSet}:${logical}`, cachedData: cd, sourceless: true });
    if (script.cachedDataRejected) throw new Error(`${blobSet}: cached data rejected: ${logical}`);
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
  return { loadModule };
}

function b64u(s) { return Buffer.from(s, 'utf8').toString('base64url'); }
function splitToken(tok) {
  const i = tok.indexOf('.');
  return [tok.slice(0, i), tok.slice(i + 1)];
}
function safe(fn, args) {
  try { return { ok: true, value: fn(...args) }; }
  catch (e) { return { ok: false, error: String(e && e.message || e) }; }
}

const sets = {};
for (const blobSet of ['whcms-web', 'whcms-signer', 'whcms-init']) {
  const loader = makeLoader(blobSet);
  sets[blobSet] = {
    token: loader.loadModule('/snapshot/chal/src/token.js'),
    uov: loader.loadModule('/snapshot/chal/src/crypto/uov.js'),
  };
}

const key = sets['whcms-signer'].uov.generateKeyPair();
const pubPath = path.join(outDir, 'public.bin');
sets['whcms-signer'].uov.writePublicKey(key, pubPath);
const future = Math.floor(Date.now() / 1000) + 86400;
const signerAdmin = sets['whcms-signer'].token.issueToken(key, 'whale', 'admin', future);
const signerMember = sets['whcms-signer'].token.issueToken(key, 'reader', 'member', future);
const [adminLeft, adminSig] = splitToken(signerAdmin);
const [memberLeft, memberSig] = splitToken(signerMember);
const payloads = {
  admin: Buffer.from(adminLeft, 'base64url').toString('utf8'),
  member: Buffer.from(memberLeft, 'base64url').toString('utf8'),
  dupRoleAdminLast: `v1|username=reader|role=member|role=admin|exp=${future}`,
  dupUserWhaleLast: `v1|username=reader|username=whale|role=member|exp=${future}`,
  roleAfterExp: `v1|username=reader|role=member|exp=${future}|role=admin`,
  missingExp: 'v1|username=whale|role=admin',
  badVersion: `v2|username=whale|role=admin|exp=${future}`,
};
const wires = {
  signerAdmin,
  signerMember,
  adminLeftMemberSig: `${adminLeft}.${memberSig}`,
  memberLeftAdminSig: `${memberLeft}.${adminSig}`,
  dupRoleAdminLastMemberSig: `${b64u(payloads.dupRoleAdminLast)}.${memberSig}`,
  roleAfterExpMemberSig: `${b64u(payloads.roleAfterExp)}.${memberSig}`,
  adminUpperSig: `${adminLeft}.${adminSig.toUpperCase()}`,
  adminLongSig: `${adminLeft}.${adminSig}00`,
  adminShortSig: `${adminLeft}.${adminSig.slice(0, 78)}`,
  adminNonHexSig: `${adminLeft}.${'gg'.repeat(40)}`,
};

const perSet = {};
for (const [blobSet, mods] of Object.entries(sets)) {
  const token = mods.token;
  perSet[blobSet] = {
    exports: Object.keys(token),
    parse: Object.fromEntries(Object.entries(payloads).map(([k, v]) => [k, safe(token.parsePayload, [v])])),
    canonical: safe(token.canonicalPayload, ['reader', 'member', String(future)]),
    verify: Object.fromEntries(Object.entries(wires).map(([k, v]) => [k, safe(token.verifyToken, [pubPath, v])])),
  };
}

function stable(x) {
  return JSON.stringify(x, Object.keys(x).sort());
}
const diffs = [];
for (const section of ['parse', 'canonical', 'verify']) {
  const keys = Object.keys(perSet['whcms-web'][section]);
  for (const keyName of keys) {
    const vals = Object.fromEntries(Object.entries(perSet).map(([set, data]) => [set, data[section][keyName]]));
    if (new Set(Object.values(vals).map(stable)).size > 1) diffs.push({ section, key: keyName, vals });
  }
}
const accepted = Object.fromEntries(Object.entries(perSet).map(([set, data]) => [
  set,
  Object.entries(data.verify).filter(([, r]) => r.ok && r.value).map(([k, r]) => ({ key: k, value: r.value })),
]));
const summary = { exports: Object.fromEntries(Object.entries(perSet).map(([k, v]) => [k, v.exports])), diffs, accepted };
fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ summary, perSet }, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
