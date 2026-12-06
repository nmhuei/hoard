function make(){let vals=[{i:0},{i:1},{i:2},{i:3}]; let t=[];t.length=0xfffffffd;let a=[vals[0]];a.constructor={[Symbol.species]:function(){return t}};let r=a.concat(vals.slice(1)); r.length=0xffffffff; Object.defineProperty(r,'4294967295',{value:'X',enumerable:true,configurable:true,writable:true}); return r;}
for(let newlen of [0,1,0xfffffffd,0xfffffffe,0xffffffff]){
 let r=make(); try{r.length=newlen; console.log('set',newlen,'len',r.length,'keys',Reflect.ownKeys(r).join(',')); for(let k of Reflect.ownKeys(r)) console.log(k,Object.getOwnPropertyDescriptor(r,k),r[k]);}catch(e){console.log('ERR',newlen,e.name,e.message)}
}
