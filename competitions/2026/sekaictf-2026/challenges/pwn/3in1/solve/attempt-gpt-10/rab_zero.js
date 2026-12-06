let ab=new ArrayBuffer(16,{maxByteLength:16}); let u=new Uint8Array(ab); for(let i=0;i<16;i++)u[i]=i+1; ab.resize(4); ab.resize(16); console.log(Array.from(new Uint8Array(ab)).join(','));
