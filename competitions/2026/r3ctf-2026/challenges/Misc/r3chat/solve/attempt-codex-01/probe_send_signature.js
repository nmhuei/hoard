const { ChatClient } = require("./asar/electron/chat-client.js");
const crypto = require("crypto");
function sleep(ms){return new Promise(r=>setTimeout(r,ms));}
async function main(){
  const host=process.argv[2], port=Number(process.argv[3]);
  const c=new ChatClient({host,port});
  const suffix=crypto.randomBytes(4).toString('hex');
  await c.register(`codex_sig_${suffix}`, crypto.randomBytes(8).toString('hex'), `CodexSig ${suffix}`);
  const contacts=await c.getContacts();
  const bot=contacts.find(x=>x.username&&x.username.startsWith('sexygirl'))||contacts[0];
  c._connectWS(); await sleep(1000);
  const cases=[
    ['id,body,msg', [bot.id, 'sig test A', `m_${suffix}_a`]],
    ['msg,id,body', [`m_${suffix}_b`, bot.id, 'sig test B']],
    ['body,id,msg', ['sig test C', bot.id, `m_${suffix}_c`]],
    ['id,msg,body', [bot.id, `m_${suffix}_d`, 'sig test D']],
  ];
  for (const [name,args] of cases){
    try { console.log('TRY', name, JSON.stringify(args)); const r=c.sendDM(...args); console.log('OK', name, r); }
    catch(e){ console.log('ERRCASE', name, e && e.message); }
  }
  await sleep(3000);
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
