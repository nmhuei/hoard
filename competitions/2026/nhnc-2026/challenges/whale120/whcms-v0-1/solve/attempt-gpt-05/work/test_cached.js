const fs=require('fs'), vm=require('vm');
const cd=fs.readFileSync('work/pkg-extract-web/snapshot__chal__src__server.js.type0.brdec');
for (const len of [0,1,10,100,1000,10000,141594,396552,500000]) {
  const src=' '.repeat(len);
  try {
    const s=new vm.Script(src,{cachedData:cd,filename:'/snapshot/chal/src/server.js'});
    console.log('len',len,'rejected',s.cachedDataRejected);
  } catch(e) { console.log('len',len,'err',e.message); }
}
