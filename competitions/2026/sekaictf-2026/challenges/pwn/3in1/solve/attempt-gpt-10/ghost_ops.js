function make(n=4, base=0xfffffffd){let vals=Array.from({length:n},(_,i)=>({i})); let t=[];t.length=base;let a=[vals[0]];a.constructor={[Symbol.species]:function(){return t}};return a.concat(vals.slice(1));}
function safe(label, f){try{let v=f(); console.log(label,'OK',v);}catch(e){console.log(label,'ERR',e.name,e.message);}}
let r=make(); r.length=0xffffffff;
for (let op of [
 ['define4294967295',()=>Object.defineProperty(r,'4294967295',{value:'X',enumerable:true,configurable:true,writable:true})],
 ['assign4294967295',()=>r[4294967295]='Y'],
 ['delete4294967295',()=>delete r[4294967295]],
 ['prevent',()=>Object.preventExtensions(r)],
 ['freeze',()=>Object.freeze(r)],
 ['seal',()=>Object.seal(r)],
 ['keys',()=>Object.keys(r).slice(-10).join(',')],
 ['values',()=>Object.values(r).slice(-10).join(',')],
 ['entries',()=>JSON.stringify(Object.entries(r).slice(-10))],
 ['spread',()=>{let o={...r}; return Reflect.ownKeys(o).join(',')}],
 ['assign',()=>{let o={}; Object.assign(o,r); return Reflect.ownKeys(o).join(',')}],
 ['fromEntries',()=>Object.fromEntries(Object.entries(r))],
]) safe(op[0],op[1]);
console.log('keys final',Reflect.ownKeys(r).join(','));
for (let k of Reflect.ownKeys(r)) console.log(k, Object.hasOwn(r,k), Object.getOwnPropertyDescriptor(r,k), r[k]);
