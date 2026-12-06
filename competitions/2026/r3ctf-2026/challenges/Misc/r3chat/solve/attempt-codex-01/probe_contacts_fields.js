const { ChatClient } = require('./asar/electron/chat-client.js');
const crypto = require('crypto');
async function main(){
 const [host, portS] = process.argv.slice(2); const port=Number(portS);
 const cases = [
  {u:'aaaa_'+crypto.randomBytes(3).toString('hex'), d:'AAAA <img src=x onerror=alert(1)>', bio:'bio https://www.google.com/?bio=1', status:'status'},
  {u:'zzzz_'+crypto.randomBytes(3).toString('hex'), d:'ZZZZ', bio:'bio2', status:'status2'},
 ];
 for (const k of cases) {
  const c=new ChatClient({host,port});
  const pass=crypto.randomBytes(8).toString('hex');
  const me=await c.register(k.u, pass, k.d);
  try { await c.updateProfile(k.d, k.bio, k.status); } catch(e) { console.log('update err', e.message); }
  console.log('made', JSON.stringify({me, pass, fields:k}));
 }
 const c=new ChatClient({host,port});
 await c.register('order_'+crypto.randomBytes(3).toString('hex'), crypto.randomBytes(8).toString('hex'), 'OrderProbe');
 const contacts=await c.getContacts();
 console.log('contacts', JSON.stringify(contacts));
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
