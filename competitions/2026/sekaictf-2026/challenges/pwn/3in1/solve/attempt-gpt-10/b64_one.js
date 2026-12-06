let s="l5uHAHg9s7fy4g0nlcJE1+dml/jud\nGN2\n4XyKAUMJ\t/MOOtxOlz8jlHd8CK";
let ab=new ArrayBuffer(45,{maxByteLength:100}); let u=new Uint8Array(ab); u.fill(0x41);
let opts={ get alphabet(){ console.log('getter'); return 'base64'; }};
try { let r=u.setFromBase64(s, opts); console.log('ret', JSON.stringify(r)); } catch(e){ console.log('throw', e.name, e.message); }
console.log('after');
