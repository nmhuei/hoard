function make(){let vals=[{i:0},{i:1},{i:2},{i:3}]; let t=[];t.length=0xfffffffd;let a=[vals[0]];a.constructor={[Symbol.species]:function(){return t}};let r=a.concat(vals.slice(1)); r.length=0xffffffff; Object.defineProperty(r,'4294967295',{value:'X',enumerable:true,configurable:true,writable:true}); return r;}
let r=make();
for (let h of [{}, {ownKeys(t){return Reflect.ownKeys(t)}}, {getOwnPropertyDescriptor(t,k){return Reflect.getOwnPropertyDescriptor(t,k)}}, {ownKeys(t){return Reflect.ownKeys(t)}, getOwnPropertyDescriptor(t,k){return Reflect.getOwnPropertyDescriptor(t,k)}}]) {
 let p=new Proxy(r,h); try{console.log('keys',Reflect.ownKeys(p).join(','));}catch(e){console.log('err keys',e.name,e.message)}
 try{console.log('names',Object.getOwnPropertyNames(p).join(','));}catch(e){console.log('err names',e.name,e.message)}
}
