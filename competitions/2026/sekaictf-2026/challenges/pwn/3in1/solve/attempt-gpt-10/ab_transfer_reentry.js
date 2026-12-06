function dumpAB(label, ab){ try{let u=new Uint8Array(ab); console.log(label,'len',ab.byteLength,'det',ab.detached,'bytes',Array.from(u).slice(0,8).join(','));}catch(e){console.log(label,'ERR',e.name,e.message);}}
function test(name, action){ console.log('---',name); let ab=new ArrayBuffer(16,{maxByteLength:64}); let u=new Uint8Array(ab); for(let i=0;i<16;i++)u[i]=i+1; let inner; let arg={valueOf(){console.log('valueOf'); try{inner=action(ab)}catch(e){console.log('acterr',e.name,e.message)}; return 8;}}; let outer; try{outer=ab.transfer(arg); console.log('outer ok');}catch(e){console.log('outer err',e.name,e.message);} dumpAB('ab',ab); if(inner) dumpAB('inner',inner); if(outer) dumpAB('outer',outer); if(inner&&outer){ try{new Uint8Array(inner)[0]=0x77; console.log('after inner write outer0', new Uint8Array(outer)[0]);}catch(e){console.log('writeerr',e.name,e.message)} }}
test('resize0', ab=>{ab.resize(0)});
test('resize32', ab=>{ab.resize(32)});
test('transfer', ab=>ab.transfer());
test('transfer0', ab=>ab.transfer(0));
test('tff', ab=>ab.transferToFixedLength());
test('slice', ab=>ab.slice(0,8));
