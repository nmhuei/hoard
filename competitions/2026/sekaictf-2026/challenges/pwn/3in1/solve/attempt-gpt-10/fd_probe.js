(async()=>{
 for(let i=0;i<12;i++){
  let p='/proc/self/fd/'+i;
  try{ let m=await import(p); console.log('OK',p,Object.keys(m).join(',')); }
  catch(e){ console.log('ERR',p,e.name,e.message); }
 }
})();
