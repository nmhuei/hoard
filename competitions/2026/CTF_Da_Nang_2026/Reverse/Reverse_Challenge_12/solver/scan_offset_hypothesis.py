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
def ev(s,k):
    x=np.array([ord(ch)-k for ch in s],dtype=np.float32).reshape(1,16)
    h=np.maximum(x@W1.T+b1,0); out=(h@W2.T+b2).ravel(); return out,float(out[1]-out[0])
def best(k, obj='diff', direction='max'):
    coeff={'diff':W2[1]-W2[0], 'out0':W2[0], 'out1':W2[1]}[obj]
    choices=[]
    for i,(p0,p1) in enumerate(pairs):
        vals=[]
        for c0 in chars:
            for c1 in chars:
                h=max(float(W1[i,p0])*(c0-k)+float(W1[i,p1])*(c1-k)+float(b1[i]),0.0)
                vals.append((float(coeff[i])*h,c0,c1))
        v=max(vals) if direction=='max' else min(vals)
        choices.append((v[1],v[2]))
    return make(choices)
seen=set(); count=0
for obj,direction in [('diff','max'),('diff','min'),('out1','max'),('out0','min'),('out0','max')]:
  print('PASS',obj,direction,flush=True)
  for k in range(0,161):
    s=best(k,obj,direction)
    if s in seen: continue
    seen.add(s); count+=1
    out,d=ev(s,k)
    r=requests.post(url,json={'password':s},verify=False,timeout=5)
    txt=r.text.strip()
    if 'true' in txt.lower():
        print('FOUND',obj,direction,'k',k,repr(s),'out',out,'diff',d,'resp',r.status_code,txt,flush=True)
        raise SystemExit
    if count%25==0:
        print('tested',count,'last',obj,direction,'k',k,repr(s),'resp',r.status_code,txt,flush=True)
    time.sleep(0.02)
print('done tested',count,'unique no hit')
