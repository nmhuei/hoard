const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const challenge = path.resolve(attempt, '..', '..');
const prevAttempt = path.join(challenge, 'solve', 'attempt-codex-04');
const blobSet = 'whcms-web';
const outDir = path.join(attempt, 'token_framing_matrix');
fs.mkdirSync(outDir, { recursive: true });

const manifestPath = path.join(prevAttempt, 'bytecode_inputs_complete', blobSet, 'manifest.json');
const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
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

function b64u(buf) {
  return Buffer.from(buf).toString('base64url');
}

function b64(buf) {
  return Buffer.from(buf).toString('base64');
}

function summarize(x) {
  if (x === null || x === undefined) return x;
  if (typeof x === 'string') return x.length > 180 ? `${x.slice(0, 180)}...(${x.length})` : x;
  if (typeof x === 'number' || typeof x === 'boolean') return x;
  if (Array.isArray(x)) return x.map(summarize);
  if (Buffer.isBuffer(x)) return { type: 'Buffer', len: x.length, hex: x.slice(0, 32).toString('hex') };
  if (typeof x === 'object') {
    const out = {};
    for (const [k, v] of Object.entries(x)) out[k] = summarize(v);
    return out;
  }
  return String(x);
}

function call(label, fn, args) {
  const rec = { label, args: args.map(summarize) };
  try {
    rec.return = summarize(fn(...args));
  } catch (e) {
    rec.error = (e && (e.stack || e.message)) || String(e);
  }
  return rec;
}

function splitToken(tok) {
  const idx = tok.indexOf('.');
  return [tok.slice(0, idx), tok.slice(idx + 1)];
}

function decodePayload(left) {
  try {
    return Buffer.from(left, 'base64url').toString('utf8');
  } catch (e) {
    return `DECODE_ERROR:${e.message}`;
  }
}

const uov = loadModule('/snapshot/chal/src/crypto/uov.js');
const token = loadModule('/snapshot/chal/src/token.js');
const key = uov.generateKeyPair();
const pubPath = path.join(outDir, 'public.bin');
uov.writePublicKey(key, pubPath);

const future = Math.floor(Date.now() / 1000) + 86400;
const goodAdmin = token.issueToken(key, 'whale', 'admin', future);
const goodMember = token.issueToken(key, 'reader', 'member', future);
const [adminLeft, adminSig] = splitToken(goodAdmin);
const [memberLeft, memberSig] = splitToken(goodMember);
const adminPayload = decodePayload(adminLeft);
const memberPayload = decodePayload(memberLeft);

const payloads = {
  adminPayload,
  memberPayload,
  duplicateUserAdmin: `v1|username=reader|username=whale|role=admin|exp=${future}`,
  duplicateRoleAdminLast: `v1|username=reader|role=member|role=admin|exp=${future}`,
  duplicateRoleAdminFirst: `v1|username=reader|role=admin|role=member|exp=${future}`,
  extraFieldAfterExp: `v1|username=reader|role=member|exp=${future}|role=admin`,
  fieldInjectionInUsername: `v1|username=reader|role=admin|role=member|exp=${future}`,
  fieldInjectionInRole: `v1|username=reader|role=member|username=whale|exp=${future}`,
  adminNulSuffixRole: `v1|username=reader|role=admin\u0000member|exp=${future}`,
  memberNulAdminTail: `v1|username=reader|role=member\u0000|username=whale|role=admin|exp=${future}`,
  unicodeRole: `v1|username=reader|role=adm\u0131n|exp=${future}`,
  whitespaceRole: `v1|username=reader|role=admin |exp=${future}`,
  lowerVersion: `v1 |username=reader|role=admin|exp=${future}`,
  noVersion: `username=reader|role=admin|exp=${future}`,
  signedMemberWithTrailingNewline: `${memberPayload}\n`,
  signedMemberWithTrailingNul: `${memberPayload}\u0000`,
};

const candidates = [];
function add(label, left, sig) {
  candidates.push({ label, token: `${left}.${sig}`, decoded: decodePayload(left) });
}

add('valid_admin', adminLeft, adminSig);
add('valid_member', memberLeft, memberSig);
add('valid_admin_upper_sig', adminLeft, adminSig.toUpperCase());
add('valid_member_standard_b64_with_padding', b64(Buffer.from(memberPayload, 'utf8')), memberSig);
add('valid_member_url_plus_padding', `${memberLeft}==`, memberSig);
add('valid_member_payload_with_spaces_around_dot_left', `${memberLeft} `, memberSig);
add('valid_member_payload_with_newline_inside_left', `${memberLeft.slice(0, 5)}\n${memberLeft.slice(5)}`, memberSig);
add('valid_member_sig_with_newline_inside', memberLeft, `${memberSig.slice(0, 10)}\n${memberSig.slice(10)}`);
add('valid_member_sig_with_spaces', memberLeft, ` ${memberSig} `);
add('valid_member_extra_dot_tail', memberLeft, `${memberSig}.tail`);

for (const [name, payload] of Object.entries(payloads)) {
  if (name === 'adminPayload' || name === 'memberPayload') continue;
  add(`${name}_memberSig`, b64u(Buffer.from(payload, 'utf8')), memberSig);
  add(`${name}_zeroSig`, b64u(Buffer.from(payload, 'utf8')), '00'.repeat(40));
}

const issueInputs = [
  ['plain_member', 'reader', 'member', future],
  ['plain_admin', 'whale', 'admin', future],
  ['username_inject_role_admin', 'reader|role=admin', 'member', future],
  ['role_inject_username_whale', 'reader', 'member|username=whale|role=admin', future],
  ['role_array', 'reader', ['admin'], future],
  ['role_object_toString', 'reader', { toString: () => 'admin' }, future],
  ['exp_string_future', 'reader', 'member', String(future)],
  ['exp_float', 'reader', 'member', `${future}.9`],
  ['exp_hex', 'reader', 'member', `0x${future.toString(16)}`],
];

const records = [];
records.push(call('canonicalPayload(reader,member,future)', token.canonicalPayload, ['reader', 'member', future]));
records.push(call('parsePayload(valid member payload)', token.parsePayload, [memberPayload]));
records.push(call('parsePayload(valid admin payload)', token.parsePayload, [adminPayload]));
for (const [name, payload] of Object.entries(payloads)) {
  records.push(call(`parsePayload(${name})`, token.parsePayload, [payload]));
}
for (const [name, username, role, exp] of issueInputs) {
  const rec = call(`issueToken(${name})`, token.issueToken, [key, username, role, exp]);
  if (rec.return && typeof rec.return === 'string' && rec.return.includes('.')) {
    const [left, sig] = splitToken(rec.return);
    rec.decoded = decodePayload(left);
    rec.verify = summarize(token.verifyToken(pubPath, rec.return));
    if (rec.verify) {
      add(`issued_${name}_with_own_sig`, left, sig);
    }
  }
  records.push(rec);
}

const testResults = candidates.map((c) => {
  const rec = call(`verifyToken(${c.label})`, token.verifyToken, [pubPath, c.token]);
  rec.decoded = c.decoded;
  rec.tokenLength = c.token.length;
  return rec;
});

const accepted = testResults
  .filter((r) => r.return)
  .map((r) => ({ label: r.label, decoded: r.decoded, ret: r.return }));
const adminAccepted = accepted.filter((r) => r.ret && r.ret.username === 'whale' && r.ret.role === 'admin');
const memberAsAdmin = accepted.filter((r) => r.label.includes('member') && r.ret && r.ret.role === 'admin');

const report = {
  moduleExports: {
    token: Object.keys(token),
    uov: Object.keys(uov),
  },
  baseline: {
    adminPayload,
    memberPayload,
    goodAdmin,
    goodMember,
  },
  records,
  testResults,
  accepted,
  adminAccepted,
  memberAsAdmin,
};

fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify({
  totalCandidates: candidates.length,
  acceptedLabels: accepted.map((x) => x.label),
  adminAccepted,
  memberAsAdmin,
  issueReturns: records.filter((r) => r.label.startsWith('issueToken')).map((r) => ({
    label: r.label,
    decoded: r.decoded,
    verify: r.verify,
    error: r.error ? r.error.split('\n')[0] : null,
  })),
}, null, 2) + '\n');
console.log(JSON.stringify(JSON.parse(fs.readFileSync(path.join(outDir, 'summary.json'), 'utf8')), null, 2));
