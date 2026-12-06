const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const outDir = path.join(attempt, 'token_signed_span_introspect');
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

function b64u(s) {
  return Buffer.from(s, 'utf8').toString('base64url');
}

function splitToken(tok) {
  const idx = tok.indexOf('.');
  return [tok.slice(0, idx), tok.slice(idx + 1)];
}

function decodeB64u(left) {
  try {
    return Buffer.from(left, 'base64url').toString('utf8');
  } catch (e) {
    return `DECODE_ERROR:${e.message}`;
  }
}

function safeCall(fn, args) {
  try {
    return { ok: true, value: fn(...args) };
  } catch (e) {
    return { ok: false, error: String((e && e.stack) || e) };
  }
}

function summarizeBytes(v) {
  if (Buffer.isBuffer(v)) return { type: 'Buffer', len: v.length, utf8: v.toString('utf8'), hex: v.toString('hex') };
  if (typeof v === 'string') return { type: 'string', len: v.length, utf8: v, hex: Buffer.from(v).toString('hex') };
  return { type: typeof v, repr: String(v) };
}

const uov = loadModule('/snapshot/chal/src/crypto/uov.js');
const verifyCalls = [];
const realVerify = uov.verify;
uov.verify = function wrappedVerify(...args) {
  const rec = {
    index: verifyCalls.length,
    argc: args.length,
    args: args.map((arg) => summarizeBytes(arg)),
    pub: typeof args[0] === 'string' ? args[0] : summarizeBytes(args[0]),
    instanceId: args.length >= 4 ? summarizeBytes(args[1]) : null,
    msg: summarizeBytes(args.length >= 4 ? args[2] : args[1]),
    sig: summarizeBytes(args.length >= 4 ? args[3] : args[2]),
  };
  verifyCalls.push(rec);
  try {
    const ret = realVerify.apply(this, args);
    rec.return = ret;
    return ret;
  } catch (e) {
    rec.error = String((e && e.stack) || e);
    throw e;
  }
};

const token = loadModule('/snapshot/chal/src/token.js');
const key = uov.generateKeyPair();
const pubPath = path.join(outDir, 'public.bin');
uov.writePublicKey(key, pubPath);

const future = Math.floor(Date.now() / 1000) + 86400;
const goodMember = token.issueToken(key, 'reader', 'member', future);
const goodAdmin = token.issueToken(key, 'whale', 'admin', future);
const [memberLeft, memberSig] = splitToken(goodMember);
const [adminLeft, adminSig] = splitToken(goodAdmin);
const memberPayload = decodeB64u(memberLeft);
const adminPayload = decodeB64u(adminLeft);

const payloads = {
  validMember: memberPayload,
  validAdmin: adminPayload,
  memberThenAdminRole: `v1|username=reader|role=member|role=admin|exp=${future}`,
  adminThenMemberRole: `v1|username=reader|role=admin|role=member|exp=${future}`,
  expThenAdminRole: `v1|username=reader|role=member|exp=${future}|role=admin`,
  duplicateExpLateFuture: `v1|username=reader|role=member|exp=1|exp=${future}|role=admin`,
  duplicateExpLatePast: `v1|username=reader|role=admin|exp=${future}|exp=1`,
  duplicateUsernameLateWhale: `v1|username=reader|username=whale|role=member|exp=${future}`,
  percentAdmin: `v1|username=reader|role=member%7Crole=admin|exp=${future}`,
  nulAdminSuffix: `v1|username=reader|role=member\u0000|role=admin|exp=${future}`,
  newlineAdminSuffix: `v1|username=reader|role=member\n|role=admin|exp=${future}`,
  objectStyleRole: `v1|username=reader|role[]=member|role=admin|exp=${future}`,
  emptyKeyAdmin: `v1|username=reader|role=member|=role=admin|exp=${future}`,
  keyWithEqual: `v1|username=reader|role=member=admin|exp=${future}`,
  trailingPipe: `${memberPayload}|`,
  leadingPipe: `|${memberPayload}`,
};

const candidates = [];
for (const [name, payload] of Object.entries(payloads)) {
  for (const sigKind of ['memberSig', 'adminSig', 'zeroSig']) {
    const sig = sigKind === 'memberSig' ? memberSig : sigKind === 'adminSig' ? adminSig : '00'.repeat(40);
    candidates.push({ label: `${name}_${sigKind}`, payload, token: `${b64u(payload)}.${sig}` });
  }
}
candidates.push({ label: 'validMember_originalWire', payload: memberPayload, token: goodMember });
candidates.push({ label: 'validAdmin_originalWire', payload: adminPayload, token: goodAdmin });
candidates.push({ label: 'memberLeftWithPadding_memberSig', payload: memberPayload, token: `${memberLeft}==.${memberSig}` });
candidates.push({ label: 'memberLeftWithGarbageSuffix_memberSig', payload: memberPayload, token: `${memberLeft}AA.${memberSig}` });

const results = [];
for (const cand of candidates) {
  const before = verifyCalls.length;
  const parsed = safeCall(token.parsePayload, [cand.payload]);
  const parsedObject = parsed.ok && parsed.value && typeof parsed.value === 'object';
  const canonical = parsedObject ? safeCall(token.canonicalPayload, [parsed.value.username, parsed.value.role, parsed.value.exp]) : null;
  const verified = safeCall(token.verifyToken, [pubPath, cand.token]);
  const calls = verifyCalls.slice(before);
  const decodedLeft = decodeB64u(cand.token.split('.')[0]);
  const verifiedMsg = calls[0] && calls[0].msg && calls[0].msg.utf8;
  results.push({
    label: cand.label,
    decodedLeft,
    parsed,
    canonical,
    verified,
    verifyCallCount: calls.length,
    verifyCalls: calls,
    decodedEqualsVerifiedMsg: decodedLeft === verifiedMsg,
    payloadEqualsVerifiedMsg: cand.payload === verifiedMsg,
    canonicalEqualsVerifiedMsg: canonical && canonical.ok ? canonical.value === verifiedMsg : null,
  });
}

const anomalies = results.filter((r) => {
  const accepted = r.verified.ok && r.verified.value;
  const verifyMsgMismatch = r.verifyCallCount > 0 && !r.decodedEqualsVerifiedMsg;
  const adminParseWithMemberSig = /memberSig/.test(r.label) && r.parsed.ok && r.parsed.value && r.parsed.value.role === 'admin';
  return accepted || verifyMsgMismatch || adminParseWithMemberSig;
});

const summary = {
  moduleExports: { token: Object.keys(token), uov: Object.keys(uov) },
  baselines: { memberPayload, adminPayload, memberSigLen: memberSig.length, adminSigLen: adminSig.length },
  candidateCount: candidates.length,
  verifyCallCount: verifyCalls.length,
  accepted: results.filter((r) => r.verified.ok && r.verified.value).map((r) => ({
    label: r.label,
    decodedLeft: r.decodedLeft,
    value: r.verified.value,
    verifiedMsg: r.verifyCalls[0] && r.verifyCalls[0].msg && r.verifyCalls[0].msg.utf8,
  })),
  mismatchedSignedSpan: results.filter((r) => r.verifyCallCount > 0 && !r.decodedEqualsVerifiedMsg).map((r) => r.label),
  adminParsedWithMemberSig: results.filter((r) => /memberSig/.test(r.label) && r.parsed.ok && r.parsed.value && r.parsed.value.role === 'admin').map((r) => ({
    label: r.label,
    parsed: r.parsed.value,
    accepted: !!(r.verified.ok && r.verified.value),
    verifiedMsg: r.verifyCalls[0] && r.verifyCalls[0].msg && r.verifyCalls[0].msg.utf8,
  })),
};

fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ summary, anomalies, results }, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
