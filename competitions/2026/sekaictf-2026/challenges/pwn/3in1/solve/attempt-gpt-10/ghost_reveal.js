function make(vals, base=0xfffffffe){let t=[];t.length=base;let a=[vals[0]];a.constructor={[Symbol.species]:function(){return t}};let r=a.concat(vals.slice(1));return r;}
let A={name:'A'},B={name:'B'},C={name:'C'},D={name:'D'};
let r=make([A,B,C,D],0xfffffffd);
console.log('len',r.length,'keys',Reflect.ownKeys(r).join(','));
for(let k of Reflect.ownKeys(r)) console.log('key',String(k),'has',Object.hasOwn(r,k),'in',k in r,'desc',Object.getOwnPropertyDescriptor(r,k),'val',r[k]);
r.length=0xffffffff;
console.log('after len',r.length,'keys',Reflect.ownKeys(r).join(','));
for(let k of Reflect.ownKeys(r)) console.log('key2',String(k),'has',Object.hasOwn(r,k),'in',k in r,'desc',Object.getOwnPropertyDescriptor(r,k),'val',r[k]);
console.log('get 4294967293',r[4294967293],'4294967294',r[4294967294],'4294967295',r[4294967295],'0',r[0]);
