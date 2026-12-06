
const fs = require('fs');
const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const outPath = process.argv[3];
const initial = input.array;
const keys = input.keys;
const target = 0xc7d65;

function b64uri(x) {
  const alpha = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/=';
  let out = '', bc = 0, bs, ch, idx = 0;
  while ((ch = x.charAt(idx++))) {
    ch = alpha.indexOf(ch);
    if (~ch && (bs = bc % 4 ? bs * 64 + ch : ch, bc++ % 4)) {
      out += String.fromCharCode(0xff & bs >> ((-2 * bc) & 6));
    }
  }
  let pct = '';
  for (let i = 0; i < out.length; i++) pct += '%' + ('00' + out.charCodeAt(i).toString(16)).slice(-2);
  return decodeURIComponent(pct);
}

function rc4(blob, key) {
  let data = b64uri(blob);
  let s = [], j = 0, x, out = '';
  for (let i = 0; i < 256; i++) s[i] = i;
  for (let i = 0; i < 256; i++) {
    j = (j + s[i] + key.charCodeAt(i % key.length)) % 256;
    x = s[i]; s[i] = s[j]; s[j] = x;
  }
  let i = 0; j = 0;
  for (let n = 0; n < data.length; n++) {
    i = (i + 1) % 256;
    j = (j + s[i]) % 256;
    x = s[i]; s[i] = s[j]; s[j] = x;
    out += String.fromCharCode(data.charCodeAt(n) ^ s[(s[i] + s[j]) % 256]);
  }
  return out;
}

function dec(arr, index, key) {
  return rc4(arr[index - 0x71], key);
}

const calls = [
  [0x11a, '[NPM', 1, 1],
  [0x10b, 'IFnh', 1, 2],
  [0x0c0, 'Q)ub', -1, 3],
  [0x0fa, '*]vM', -1, 4],
  [0x14e, '@yo!', -1, 5],
  [0x18d, '@yo!', -1, 6],
  [0x0e9, 'HPg5', 1, 7],
  [0x0b8, 'kbFl', 1, 8],
  [0x138, 'c*Uk', -1, 9],
  [0x182, 'FRnG', -1, 10],
];

function score(arr) {
  const p = calls.map(([idx, key, sign, div]) => sign * parseInt(dec(arr, idx, key)) / div);
  return p[0] + p[1] + p[2] * p[3] + p[4] * p[5] + p[6] * p[7] + p[8] + p[9];
}

let arr = initial.slice();
let rotation = -1;
let trace = [];
for (let n = 0; n < arr.length * 3; n++) {
  try {
    const s = score(arr);
    trace.push({rotation: n, score: s, first: arr[0]});
    if (s === target) {
      rotation = n;
      break;
    }
  } catch (e) {
    trace.push({rotation: n, error: String(e), first: arr[0]});
  }
  arr.push(arr.shift());
}
if (rotation < 0) {
  fs.writeFileSync(outPath, JSON.stringify({rotation, traceTail: trace.slice(-80)}, null, 2) + '\n');
  throw new Error('rotation target not reached');
}

function printableScore(s) {
  if (!s.length) return 0;
  let good = 0;
  for (const ch of s) {
    const c = ch.charCodeAt(0);
    if ((c >= 32 && c <= 126) || ch === '\n' || ch === '\r' || ch === '\t') good++;
  }
  return good / s.length;
}

const rows = [];
for (const key of keys) {
  for (let off = 0; off < arr.length; off++) {
    try {
      const value = dec(arr, off + 0x71, key);
      const ps = printableScore(value);
      if (ps >= 0.85 && /[A-Za-z]/.test(value)) rows.push({index: off + 0x71, off, key, value, score: ps});
    } catch (_) {}
  }
}
const seen = new Set();
const unique = [];
for (const row of rows.sort((a, b) => a.value.localeCompare(b.value) || a.key.localeCompare(b.key) || a.index - b.index)) {
  if (seen.has(row.value)) continue;
  seen.add(row.value);
  unique.push(row);
}
const terms = ['flag', 'NHNC', 'read', 'admin', 'process', 'debug', 'token', 'secret', 'ws', 'socket', 'eval', 'Function', 'constructor', 'fetch', 'http', 'file', 'upload', 'cmd', 'shell', 'data-', 'querySelector', 'WebSocket'];
const suspicious = unique.filter(r => terms.some(t => r.value.toLowerCase().includes(t.toLowerCase())));
const report = {arrayLen: initial.length, keyCount: keys.length, rotation, traceTail: trace.slice(-20), candidateCount: rows.length, uniqueCount: unique.length, suspicious, unique};
fs.writeFileSync(outPath, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({
  arrayLen: report.arrayLen,
  keyCount: report.keyCount,
  rotation,
  candidateCount: rows.length,
  uniqueCount: unique.length,
  suspiciousValues: suspicious.map(r => r.value)
}, null, 2));
