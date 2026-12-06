function dumpObj(name,obj,depth=0){
  let keys=[]; try{keys=Reflect.ownKeys(obj).map(String).sort()}catch(e){}
  console.log('@@ '+name+' '+keys.join('|'));
}
let names=Reflect.ownKeys(globalThis).map(String).sort();
for (let name of names) {
  let obj; try{ obj=globalThis[name]; }catch(e){continue;}
  if (obj && (typeof obj==='function'||typeof obj==='object')) {
    dumpObj(name, obj);
    try{ if (obj.prototype) dumpObj(name+'.prototype', obj.prototype); }catch(e){}
  }
}
for (let name of ['Temporal','Intl','Iterator','Atomics','JSON','Math','Reflect','Object','Array','ArrayBuffer','SharedArrayBuffer','Uint8Array','DataView','Map','Set','WeakMap','RegExp','Promise']) {
  try { let obj=globalThis[name]; for (let k of Reflect.ownKeys(obj)) { let v=obj[k]; if (v && (typeof v==='function'||typeof v==='object') && v.prototype) dumpObj(name+'.'+String(k)+'.prototype', v.prototype); } } catch(e){}
}
