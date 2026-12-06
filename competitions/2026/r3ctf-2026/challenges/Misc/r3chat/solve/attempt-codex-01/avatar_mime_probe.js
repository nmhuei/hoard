const { ChatClient } = require('./asar/electron/chat-client.js');
async function main(){
 const [host, portS] = process.argv.slice(2); const port=Number(portS); const c=new ChatClient({host,port}); await c.login('aaaa_a9014a','681249ce7dd5da06');
 const payload=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAFgwJ/l4v9WQAAAABJRU5ErkJggg==','base64').toString('base64');
 for (const mime of ['image/jpeg','image/gif','image/png;foo=bar','image/png\nX-Test: y','image/png/../../x','image/../svg+xml','image/webp']) {
  try { console.log('TRY', JSON.stringify(mime), JSON.stringify(await c.uploadAvatar(payload,mime))); }
  catch(e) { console.log('ERR', JSON.stringify(mime), e.message); }
 }
}
main().catch(e=>{console.error('FATAL', e&&e.stack||e); process.exit(1);});
