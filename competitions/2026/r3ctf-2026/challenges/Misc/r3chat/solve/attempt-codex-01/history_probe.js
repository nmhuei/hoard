const { ChatClient } = require('./asar/electron/chat-client.js');
const crypto = require('crypto');
function sleep(ms){return new Promise(r=>setTimeout(r,ms));}
async function main(){
 const [host, portS] = process.argv.slice(2); const port=Number(portS);
 const c=new ChatClient({host,port});
 c.on('history', x => console.log('EV history', JSON.stringify(x).slice(0,4000)));
 c.on('dm', x => console.log('EV dm', JSON.stringify(x).slice(0,4000)));
 c.on('messageUpdate', x=>console.log('EV update', JSON.stringify(x).slice(0,4000)));
 const suffix=crypto.randomBytes(4).toString('hex');
 await c.register(`codex_hist_${suffix}`, crypto.randomBytes(8).toString('hex'), `Hist ${suffix}`);
 const contacts=await c.getContacts(); console.log('contacts', JSON.stringify(contacts));
 const bot=contacts.find(x=>x.username&&x.username.startsWith('sexygirl'))||contacts[0];
 c._connectWS(); await sleep(1000);
 for (const body of ['hist hello '+suffix, 'https://www.google.com/?q='+suffix]) {
   const mid=Date.now() & 0x7fffffff; console.log('send', mid, body); c.sendDM(bot.id, body, mid); await sleep(500);
 }
 for (const before of [0, 999999999, Date.now() & 0x7fffffff]) {
   try { console.log('requestHistory', bot.id, before, 50, c.requestHistory(bot.id,before,50)); } catch(e){ console.log('hist err',e.message); }
   await sleep(2000);
 }
 await sleep(8000); process.exit(0);
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
