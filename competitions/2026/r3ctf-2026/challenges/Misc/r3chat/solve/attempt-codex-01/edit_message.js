const { ChatClient } = require('./asar/electron/chat-client.js');
function sleep(ms){return new Promise(r=>setTimeout(r,ms));}
async function main(){const [host,portS,user,pass,msgId,...parts]=process.argv.slice(2); const c=new ChatClient({host,port:Number(portS)}); await c.login(user,pass); c._connectWS(); await sleep(1000); console.log('edit', msgId, parts.join(' '), c.editMessage(Number(msgId), parts.join(' '))); await sleep(2000); process.exit(0);}
main().catch(e=>{console.error(e.stack||e); process.exit(1);});
