const native = require('./asar/electron/native-loader.js');
const orig = native.netRequest;
native.netRequest = async function(...args) { console.log('NETREQ', JSON.stringify(args.slice(0,5))); return await orig.apply(this,args); };
const { ChatClient } = require('./asar/electron/chat-client.js');
(async()=>{
 const [host, portS] = process.argv.slice(2); const c=new ChatClient({host,port:Number(portS)});
 const suffix=Math.random().toString(16).slice(2,8);
 try { await c.register('route_'+suffix,'pw'+suffix,'Route'); } catch(e) { console.log('regerr', e.message); }
 for (const op of [
  async()=>c.login('route_'+suffix,'pw'+suffix),
  async()=>c.getContacts(),
  async()=>c.updateProfile('Route2','bio','status'),
  async()=>c.uploadAvatar(Buffer.from('abc').toString('base64'),'image/png'),
  async()=>c.avatarDataUrl('/avatars/nope.png'),
 ]) { try { await op(); } catch(e) { console.log('operr', e.message); } }
 process.exit(0);
})().catch(e=>{console.error(e.stack||e); process.exit(1);});
