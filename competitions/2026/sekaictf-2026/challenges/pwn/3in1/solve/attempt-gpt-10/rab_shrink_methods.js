function chk(name, fn){
  let M=32,N=8; let ab=new ArrayBuffer(M,{maxByteLength:M}); let u=new Uint8Array(ab,0,M); for(let i=0;i<M;i++)u[i]=0x11;
  let ret,err; try{ ret=fn(ab,u,N,M); }catch(e){err=e.name+':'+e.message;}
  try{ ab.resize(M); let all=Array.from(new Uint8Array(ab)); let bad=[]; for(let i=N;i<M;i++) if(all[i]!==0) bad.push([i,all[i]]); console.log(name,'err',err,'ret',ret,'bad',JSON.stringify(bad.slice(0,20)), 'all', all.join(',')); }
  catch(e){ console.log(name,'growerr',e.name,e.message,'err',err); }
}
chk('fill valueOf value', (ab,u,N)=>u.fill({valueOf(){ab.resize(N);return 0x77}},0,32));
chk('fill valueOf start', (ab,u,N)=>u.fill(0x77,{valueOf(){ab.resize(N);return 0}},32));
chk('copyWithin target', (ab,u,N)=>{for(let i=0;i<32;i++)u[i]=i+1; return u.copyWithin({valueOf(){ab.resize(N);return 0}}, 1, 16)});
chk('copyWithin start', (ab,u,N)=>{for(let i=0;i<32;i++)u[i]=i+1; return u.copyWithin(0, {valueOf(){ab.resize(N);return 1}}, 16)});
chk('set offset', (ab,u,N)=>u.set(new Uint8Array([1,2,3,4,5,6,7,8,9,10]), {valueOf(){ab.resize(N); return 0}}));
chk('sort cb', (ab,u,N)=>{for(let i=0;i<32;i++)u[i]=32-i; return u.sort((a,b)=>{ab.resize(N); return a-b;})});
chk('reverse', (ab,u,N)=>{ab.resize(N); return u.reverse();});
