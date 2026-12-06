function dump(label, arr){ console.log(label, Array.from(arr).join(',')); }
let s="l5uHAHg9s7fy4g0nlcJE1+dml/jud\nGN2\n4XyKAUMJ\t/MOOtxOlz8jlHd8CK";
function test(action){
  let ab=new ArrayBuffer(45,{maxByteLength:100});
  let u=new Uint8Array(ab); u.fill(0x41);
  let moved=null;
  let opts={ get alphabet(){ console.log('getter',action); try{ if(action==='resize42') ab.resize(42); else if(action==='resize0') ab.resize(0); else if(action==='transfer') moved=ab.transfer(); else if(action==='transfer42') moved=ab.transfer(42); else if(action==='tff42') moved=ab.transferToFixedLength(42); }catch(e){ console.log('acterr',e.name,e.message); } return 'base64'; }};
  try { let r=u.setFromBase64(s, opts); console.log('ret', JSON.stringify(r)); } catch(e){ console.log('throw', e.name, e.message); }
  try{ dump('u',u); }catch(e){ console.log('u dump err',e.name,e.message); }
  if(moved) { try{ dump('moved', new Uint8Array(moved)); }catch(e){ console.log('moved err',e.name,e.message); } }
}
for (let a of ['none','resize42','resize0','transfer','transfer42','tff42']) test(a);
