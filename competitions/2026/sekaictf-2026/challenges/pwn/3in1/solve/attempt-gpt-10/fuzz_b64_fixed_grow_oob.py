#!/usr/bin/env python3
import random, subprocess, json, pathlib, os, sys, time
RUN='./run_js_host.sh'
alpha='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=_- \n\t$#?'
random.seed(0xB64F1)
start=time.time()
for i in range(2000):
    M=random.randint(8,128)
    N=random.randint(0,M-1)
    L=random.randint(0,200)
    s=''.join(random.choice(alpha) for _ in range(L))
    opts=random.choice(['{}','{alphabet:"base64"}','{lastChunkHandling:"loose"}','{lastChunkHandling:"strict"}','{lastChunkHandling:"stop-before-partial"}','{get alphabet(){return "base64"}}','{get lastChunkHandling(){return "loose"}}','{get lastChunkHandling(){return "stop-before-partial"}}'])
    js_s=json.dumps(s)
    src=f'''
let ab=new ArrayBuffer({N},{{maxByteLength:{M}}});
let u=new Uint8Array(ab,0,{N});
ab.resize({M});
let full=new Uint8Array(ab); full.fill(0x7b,{N});
let opts={opts};
try{{ let r=u.setFromBase64({js_s}, opts); console.log('RET', JSON.stringify(r)); }}catch(e){{ console.log('THROW', e.name, e.message); }}
let bad=[]; for(let j={N}; j<{M}; ++j) if(full[j]!==0x7b) bad.push([j,full[j]]);
if(bad.length) console.log('SILENT', {i}, 'N',{N},'M',{M},'opts',JSON.stringify(opts),'s',{js_s},'bad',JSON.stringify(bad.slice(0,20)));
'''
    pathlib.Path('.b64case.js').write_text(src)
    try:
      p=subprocess.run([RUN,'.b64case.js'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=2)
    except subprocess.TimeoutExpired:
      continue
    out=p.stdout
    if 'SILENT' in out and p.returncode==0:
      pathlib.Path('b64_fixed_grow_silent.js').write_text(src)
      pathlib.Path('b64_fixed_grow_silent.out').write_text(out)
      print('FOUND', i, 'rc', p.returncode)
      print(out[:2000])
      sys.exit(0)
    if p.returncode not in (0,1,132,-4):
      print('weird rc',i,p.returncode,out[:500])
    if i%100==0:
      print('i',i,'elapsed',time.time()-start)
print('done')
