const fs=require('fs'),Module=require('module');
const LOG=process.env.WHCMS_HOOK_LOG||'/tmp/whcms_init_hook.log';
function fmt(v){try{if(Buffer.isBuffer(v))return 'buf:'+v.toString('hex'); if(typeof v==='string')return v; const j=JSON.stringify(v); return j||String(v)}catch(e){return String(v)}}
function log(...a){try{fs.appendFileSync(LOG,a.map(fmt).join(' ')+'\n')}catch(e){}}
log('INIT_HOOK',process.argv.join(' '));
const crypto=require('crypto'); for(const k of ['randomBytes','randomFillSync','randomUUID']){ if(typeof crypto[k]==='function'){ const f=crypto[k]; crypto[k]=function(...args){const r=f.apply(this,args); log('CRYPTO',k,'args',args,'ret',r); return r;};}}
const orig=Module._load;
Module._load=function(request,parent,isMain){const exp=orig.apply(this,arguments); try{if(request==='sqlite3'&&!exp.__h){exp.__h=true; for(const cname of ['Database']){const C=exp[cname]; if(C&&C.prototype) for(const m of ['run','get','all','exec']){const f=C.prototype[m]; if(typeof f==='function')C.prototype[m]=function(...args){log('SQL',m,args); return f.apply(this,args);}}} } let resolved=''; try{resolved=Module._resolveFilename(request,parent,isMain)}catch(e){}; if(String(resolved).startsWith('/snapshot/chal/src/')) log('LOADSRC',resolved,Object.keys(exp||{}));}catch(e){log('ERR',request,e&&e.stack||e)} return exp;}
