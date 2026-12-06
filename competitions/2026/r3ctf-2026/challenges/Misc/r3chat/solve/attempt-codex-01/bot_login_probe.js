const { ChatClient } = require('./asar/electron/chat-client.js');
async function main(){
 const [host, portS, user] = process.argv.slice(2); const port=Number(portS);
 const passes=['', 'password', 'SexyGirl', 'sexygirl', user, 'r3chat', 'bot', 'admin'];
 for (const pw of passes) {
   const c=new ChatClient({host,port});
   try { const r=await c.login(user,pw); console.log('OK', JSON.stringify({user,pw,r})); }
   catch(e){ console.log('ERR', JSON.stringify({user,pw,msg:e.message}).slice(0,300)); }
 }
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
