function dump(label, ab){ try{console.log(label, 'len',ab.byteLength,'det',ab.detached,'bytes',Array.from(new Uint8Array(ab)).slice(0,20).join(','));}catch(e){console.log(label,'ERR',e.name,e.message)}}
function test(name, action){console.log('---',name); let ab=new ArrayBuffer(16,{maxByteLength:64}); let u=new Uint8Array(ab); for(let i=0;i<16;i++)u[i]=i+1; let res,inner; let arg={valueOf(){console.log('vo'); try{inner=action(ab)}catch(e){console.log('acterr',e.name,e.message)}; return 0;}}; try{res=ab.slice(arg,16); console.log('slice ok');}catch(e){console.log('slice err',e.name,e.message)} dump('ab',ab); if(inner)dump('inner',inner); if(res)dump('res',res); if(inner&&res){try{new Uint8Array(inner)[0]=0x77; console.log('after inner write res0',new Uint8Array(res)[0])}catch(e){}}}
test('resize0', ab=>ab.resize(0));
test('resize8', ab=>ab.resize(8));
test('resize32', ab=>ab.resize(32));
test('transfer', ab=>ab.transfer());
test('transfer8', ab=>ab.transfer(8));
test('tff', ab=>ab.transferToFixedLength());
