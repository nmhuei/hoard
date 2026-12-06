const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const outDir = path.join(attempt, 'verify_concolic_matrix');
fs.mkdirSync(outDir, { recursive: true });

const blobSet = process.env.BLOB_SET || 'whcms-web';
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

function b64u(s) {
  return Buffer.from(s, 'utf8').toString('base64url');
}

function decodeLeft(left) {
  try { return Buffer.from(left, 'base64url').toString('utf8'); }
  catch (e) { return `DECODE_ERROR:${e.message}`; }
}

function summarize(x, depth = 0) {
  if (depth > 3) return '[depth]';
  if (x === null || x === undefined) return x;
  if (typeof x === 'string' || typeof x === 'number' || typeof x === 'boolean') return x;
  if (Buffer.isBuffer(x)) return { type: 'Buffer', len: x.length, hex: x.slice(0, 32).toString('hex') };
  if (Array.isArray(x)) return { type: 'Array', len: x.length, sample: x.slice(0, 8).map((v) => summarize(v, depth + 1)) };
  if (typeof x === 'object') {
    const out = { type: x.constructor && x.constructor.name || 'Object', keys: Object.keys(x) };
    for (const [k, v] of Object.entries(x).slice(0, 16)) out[k] = summarize(v, depth + 1);
    return out;
  }
  return String(x);
}

function call(label, fn, args) {
  const rec = { label, args: args.map((a) => summarize(a)) };
  try {
    const ret = fn(...args);
    rec.return = summarize(ret);
  } catch (e) {
    rec.error = (e && (e.stack || e.message)) || String(e);
  }
  return rec;
}

function splitToken(tok) {
  const idx = tok.indexOf('.');
  return [tok.slice(0, idx), tok.slice(idx + 1)];
}

function verify(token, pubPath, wire) {
  return call(`verify:${wire.slice(0, 80)}`, token.verifyToken, [pubPath, wire]);
}

const uov = loadModule('/snapshot/chal/src/crypto/uov.js');
const token = loadModule('/snapshot/chal/src/token.js');
const key = uov.generateKeyPair();
const pubPath = path.join(outDir, 'public.bin');
uov.writePublicKey(key, pubPath);

const future = Math.floor(Date.now() / 1000) + 86400;
const past = 1;
const goodAdmin = token.issueToken(key, 'whale', 'admin', future);
const goodMember = token.issueToken(key, 'reader', 'member', future);
const expiredAdmin = token.issueToken(key, 'whale', 'admin', past);
const [adminLeft, adminSig] = splitToken(goodAdmin);
const [memberLeft, memberSig] = splitToken(goodMember);
const adminPayload = decodeLeft(adminLeft);
const memberPayload = decodeLeft(memberLeft);

const payloads = {
  goodAdmin: adminPayload,
  goodMember: memberPayload,
  duplicateRoleLastAdmin: `v1|username=reader|role=member|role=admin|exp=${future}`,
  duplicateRoleFirstAdmin: `v1|username=reader|role=admin|role=member|exp=${future}`,
  duplicateUsernameLastWhale: `v1|username=reader|username=whale|role=member|exp=${future}`,
  extraRoleAfterExp: `v1|username=reader|role=member|exp=${future}|role=admin`,
  missingVersion: `username=whale|role=admin|exp=${future}`,
  missingExp: 'v1|username=whale|role=admin',
  emptyUsernameAdmin: `v1|username=|role=admin|exp=${future}`,
  adminNulSuffix: `v1|username=whale|role=admin\u0000member|exp=${future}`,
  memberNulThenAdmin: `v1|username=reader|role=member\u0000|username=whale|role=admin|exp=${future}`,
  signedSpanAmbiguity: `${memberPayload}|role=admin`,
  trailingNewline: `${memberPayload}\n`,
  negativeExp: 'v1|username=whale|role=admin|exp=-1',
  hexExp: `v1|username=whale|role=admin|exp=0x${future.toString(16)}`,
  floatExp: `v1|username=whale|role=admin|exp=${future}.9`,
  infinityExp: 'v1|username=whale|role=admin|exp=Infinity',
};

const records = [];
records.push(call('token.exports', () => Object.keys(token), []));
records.push(call('uov.exports', () => Object.keys(uov), []));
for (const [name, payload] of Object.entries(payloads)) {
  records.push(call(`parsePayload:${name}`, token.parsePayload, [payload]));
}

const candidates = [];
function add(label, left, sig) {
  candidates.push({ label, token: `${left}.${sig}`, decoded: decodeLeft(left), sigLen: sig.length });
}

add('valid_admin', adminLeft, adminSig);
add('valid_member', memberLeft, memberSig);
add('expired_admin_own_sig', splitToken(expiredAdmin)[0], splitToken(expiredAdmin)[1]);
add('valid_admin_upper_sig', adminLeft, adminSig.toUpperCase());
add('valid_member_url_left_with_padding', `${memberLeft}==`, memberSig);
add('valid_member_extra_dot', memberLeft, `${memberSig}.x`);
add('valid_member_sig_spaced', memberLeft, ` ${memberSig} `);
add('valid_member_sig_newline', memberLeft, `${memberSig.slice(0, 8)}\n${memberSig.slice(8)}`);
add('admin_payload_member_sig', adminLeft, memberSig);
add('member_payload_admin_sig', memberLeft, adminSig);
add('admin_payload_zero_sig', adminLeft, '00'.repeat(40));
add('admin_payload_ff_sig', adminLeft, 'ff'.repeat(40));
add('admin_payload_short_sig_39_coords', adminLeft, adminSig.slice(0, 78));
add('admin_payload_long_sig_41_coords', adminLeft, adminSig + '00');
add('admin_payload_empty_sig', adminLeft, '');
add('admin_payload_nonhex_sig', adminLeft, 'gg'.repeat(40));

for (const [name, payload] of Object.entries(payloads)) {
  if (name.startsWith('good')) continue;
  add(`${name}_memberSig`, b64u(payload), memberSig);
  add(`${name}_adminSig`, b64u(payload), adminSig);
  add(`${name}_zeroSig`, b64u(payload), '00'.repeat(40));
}

const verifyResults = [];
for (const cand of candidates) {
  const rec = verify(token, pubPath, cand.token);
  rec.candidate = { label: cand.label, decoded: cand.decoded, sigLen: cand.sigLen };
  verifyResults.push(rec);
}

const coordMutationResults = [];
for (let coord = 0; coord < adminSig.length / 2; coord++) {
  const oldByte = parseInt(adminSig.slice(coord * 2, coord * 2 + 2), 16);
  for (const val of [0, 1, 2, 250, 251, 255, (oldByte + 1) % 251]) {
    const byte = val & 0xff;
    const mut = adminSig.slice(0, coord * 2) + byte.toString(16).padStart(2, '0') + adminSig.slice(coord * 2 + 2);
    const rec = verify(token, pubPath, `${adminLeft}.${mut}`);
    coordMutationResults.push({ coord, val, accepted: !!rec.return, return: rec.return, error: rec.error ? rec.error.split('\n')[0] : null });
  }
}

const accepted = verifyResults.filter((r) => r.return).map((r) => ({
  label: r.candidate.label,
  decoded: r.candidate.decoded,
  ret: r.return,
}));
const acceptedMutations = coordMutationResults.filter((r) => r.accepted);
const summary = {
  blobSet,
  moduleExports: { token: Object.keys(token), uov: Object.keys(uov) },
  baseline: { adminPayload, memberPayload, adminSigLen: adminSig.length, memberSigLen: memberSig.length },
  candidateCount: candidates.length,
  accepted,
  adminAccepted: accepted.filter((r) => r.ret && r.ret.username === 'whale' && r.ret.role === 'admin'),
  memberSigAcceptedAsAdmin: accepted.filter((r) => /memberSig/.test(r.label) && r.ret && r.ret.role === 'admin'),
  coordMutationTrials: coordMutationResults.length,
  acceptedMutations,
};

fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ records, verifyResults, coordMutationResults }, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
