function dump(label, ab){ try{console.log(label,'ctor',ab.constructor&&ab.constructor.name,'len',ab.byteLength,'det',ab.detached,'bytes',Array.from(new Uint8Array(ab)).slice(0,12).join(','));}catch(e){console.log(label,'ERR',e.name,e.message)}}
function test(name, specfn){ console.log('---',name); let ab=new ArrayBuffer(16,{maxByteLength:64}); let u=new Uint8Array(ab); for(let i=0;i<16;i++)u[i]=i+1; let made; ab.constructor={[Symbol.species]: function(len){ console.log('species len',len); return specfn(ab,len); }}; let res; try{res=ab.slice(0,8); console.log('slice ok');}catch(e){console.log('slice err',e.name,e.message)} dump('ab',ab); if(res)dump('res',res); }
test('return same', (ab,len)=>ab);
test('return resize same', (ab,len)=>{ab.resize(8);return ab});
test('return transfer inner', (ab,len)=>ab.transfer());
test('return tiny', (ab,len)=>new ArrayBuffer(1));
test('return big', (ab,len)=>new ArrayBuffer(32));
test('return shared', (ab,len)=>new SharedArrayBuffer(len));
test('return plain', (ab,len)=>({byteLength:len}));
