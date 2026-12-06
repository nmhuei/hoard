function make(n=4, base=0xfffffffd){let vals=Array.from({length:n},(_,i)=>({i})); let t=[];t.length=base;let a=[vals[0]];a.constructor={[Symbol.species]:function(){return t}};return a.concat(vals.slice(1));}
function prep(){let r=make(); r.length=0xffffffff; Object.defineProperty(r,'4294967295',{value:'X',enumerable:true,configurable:true,writable:true}); return r;}
function safe(name, fn){try{let v=fn(); console.log(name,'OK',v);}catch(e){console.log(name,'ERR',e.name,e.message);}}
let tests={
'ownKeys':()=>Reflect.ownKeys(prep()).join(','),
'gOPN':()=>Object.getOwnPropertyNames(prep()).join(','),
'descs':()=>JSON.stringify(Object.getOwnPropertyDescriptors(prep())),
'keys':()=>Object.keys(prep()).join(','),
'values':()=>Object.values(prep()).map(x=>x&&x.i!==undefined?x.i:x).join(','),
'entries':()=>JSON.stringify(Object.entries(prep()).map(([k,v])=>[k,v&&v.i!==undefined?v.i:v])),
'json':()=>JSON.stringify(prep()),
'freeze':()=>Object.freeze(prep()),
'seal':()=>Object.seal(prep()),
'prevent':()=>Object.preventExtensions(prep()),
'forin':()=>{let out=[]; for(let k in prep()) out.push(k); return out.join(',')},
'spread':()=>Reflect.ownKeys({...prep()}).join(','),
'assign':()=>{let o={}; Object.assign(o,prep()); return Reflect.ownKeys(o).join(',')},
'fromEntries':()=>Reflect.ownKeys(Object.fromEntries(Object.entries(prep()))).join(','),
};
for (let [n,f] of Object.entries(tests)) safe(n,f);
