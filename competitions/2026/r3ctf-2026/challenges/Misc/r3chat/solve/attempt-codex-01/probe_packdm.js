const native = require('./asar/electron/native-loader.js');
const key = Buffer.alloc(native.KEY_BYTES || 32, 1);
const vals = {
  n1: 1,
  n42: 42,
  sbody: 'hello',
  smid: 'm_abc',
  bbody: Buffer.from('hello'),
};
const cases = [
  ['key,n1,sbody,n42', [key, vals.n1, vals.sbody, vals.n42]],
  ['key,n42,n1,sbody', [key, vals.n42, vals.n1, vals.sbody]],
  ['key,n42,sbody,n1', [key, vals.n42, vals.sbody, vals.n1]],
  ['key,sbody,n1,n42', [key, vals.sbody, vals.n1, vals.n42]],
  ['key,smid,n1,sbody', [key, vals.smid, vals.n1, vals.sbody]],
  ['key,bbody,n1,n42', [key, vals.bbody, vals.n1, vals.n42]],
  ['key,n42,n1,bbody', [key, vals.n42, vals.n1, vals.bbody]],
];
for (const [name,args] of cases) {
  try { const b=native.packDmSend(...args); console.log('OK', name, Buffer.isBuffer(b), b.length, b.slice(0,8).toString('hex')); }
  catch(e){ console.log('ERR', name, e.message); }
}
