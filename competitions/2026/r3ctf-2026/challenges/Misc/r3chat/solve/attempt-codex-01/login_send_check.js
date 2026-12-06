const { ChatClient } = require('./asar/electron/chat-client.js');
function sleep(ms){return new Promise(r=>setTimeout(r,ms));}
async function main(){
 const [host, portS, username, password, ...parts] = process.argv.slice(2); const port=Number(portS); const body=parts.join(' ');
 const c=new ChatClient({host,port});
 c.on('history', x => console.log('EV history', JSON.stringify(x).slice(0,4000)));
 c.on('dm', x => console.log('EV dm', JSON.stringify(x).slice(0,4000)));
 const me=await c.login(username,password); console.log('me', JSON.stringify(me));
 const contacts=await c.getContacts(); console.log('contacts', JSON.stringify(contacts));
 const bot=contacts.find(x=>x.username&&x.username.startsWith('sexygirl'))||contacts[0];
 c._connectWS(); await sleep(1000);
 const mid=Date.now() & 0x7fffffff; console.log('send', mid, body); c.sendDM(bot.id, body, mid);
 for (const delay of [2000,5000,10000,20000]) { await sleep(delay); console.log('hist after', delay); c.requestHistory(bot.id,0,20); }
 await sleep(5000); process.exit(0);
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
