const fs=require('fs'),Module=require('module');
const LOG=process.env.WHCMS_HOOK_LOG||'/tmp/whcms_hook.log';
function s(v,max=500){try{if(typeof v==='function')return `[fn ${v.name}] ${Function.prototype.toString.call(v).slice(0,max)}`; if(typeof v==='string')return v.length>max?v.slice(0,max)+'…':v; let j=JSON.stringify(v); return j&&j.length>max?j.slice(0,max)+'…':j;}catch(e){return String(v)}}
function log(...a){try{fs.appendFileSync(LOG,a.map(x=>s(x)).join(' ')+'\n')}catch(e){}}
log('HOOKX loaded',process.argv.join(' '));
if(typeof globalThis.fetch==='function'){const of=globalThis.fetch;globalThis.fetch=function(u,o){log('FETCH',u,o);return of.apply(this,arguments)}}
const orig=Module._load;
function wrapExports(exp,resolved){ if(!exp||typeof exp!=='object'||exp.__x)return exp; Object.defineProperty(exp,'__x',{value:true}); log('MOD_EXPORTS',resolved,Object.keys(exp)); for(const k of Object.keys(exp)){ if(typeof exp[k]==='function'){ const f=exp[k]; exp[k]=function(...args){log('CALL',resolved,k,'args',args); try{const r=f.apply(this,args); log('RET',resolved,k,r); return r}catch(e){log('THROW',resolved,k,e&&e.stack||e); throw e}}}} return exp; }
Module._load=function(request,parent,isMain){ const exp=orig.apply(this,arguments); try{ let resolved=''; try{resolved=Module._resolveFilename(request,parent,isMain)}catch(e){}; if(String(resolved).startsWith('/snapshot/chal/src/')) return wrapExports(exp,resolved); }catch(e){log('ERR',request,e&&e.stack||e)} return exp; };
