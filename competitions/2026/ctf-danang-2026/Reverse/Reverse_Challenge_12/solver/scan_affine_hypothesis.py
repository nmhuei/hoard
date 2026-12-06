#!/usr/bin/env python3
import numpy as np, requests, urllib3, time
urllib3.disable_warnings()
D=np.load('model_arrays.npz'); b2=D['t1']; b1=D['t2']; W1=D['t3']; W2=D['t4']
pairs=[(3,14),(2,7),(5,8),(9,1),(13,15),(10,0),(11,6),(4,12)]
chars=range(32,127)
url='https://afcb24c8-3df9-4376-a326-253ca2a01745.172.31.102.101.nip.io/api/verify'
def make(choices):
    a=['A']*16
    for (p0,p1),(c0,c1) in zip(pairs,choices): a[p0]=chr(c0); a[p1]=chr(c1)
    return ''.join(a)
def best(k,scl,obj,direction):
    coeff={'diff':W2[1]-W2[0], 'out0':W2[0], 'out1':W2[1]}[obj]
    choices=[]
    for i,(p0,p1) in enumerate(pairs):
        vals=[]
        for c0 in chars:
            for c1 in chars:
                x0=(c0-k)/scl; x1=(c1-k)/scl
                h=max(float(W1[i,p0])*x0+float(W1[i,p1])*x1+float(b1[i]),0.0)
                vals.append((float(coeff[i])*h,c0,c1))
        v=max(vals) if direction=='max' else min(vals)
        choices.append((v[1],v[2]))
    return make(choices)
seen=set(); count=0
ks=[0,16,31,32,33,48,64,79,94,95,96,100,110,120,126,127,128,160,255]
scales=[1,2,4,8,10,16,32,63.5,64,94,95,127,127.5,128,255,256]
for scl in scales:
  for k in ks:
    for obj,direction in [('diff','max'),('diff','min'),('out1','max'),('out0','max'),('out0','min')]:
      s=best(k,scl,obj,direction)
      if s in seen: continue
      seen.add(s); count+=1
      r=requests.post(url,json={'password':s},verify=False,timeout=5); txt=r.text.strip()
      if 'true' in txt.lower():
        print('FOUND','k',k,'scale',scl,obj,direction,repr(s),r.status_code,txt,flush=True); raise SystemExit
      if count%50==0: print('tested',count,'last','k',k,'scale',scl,repr(s),txt,flush=True)
      time.sleep(0.01)
print('done',count,'no hit')
