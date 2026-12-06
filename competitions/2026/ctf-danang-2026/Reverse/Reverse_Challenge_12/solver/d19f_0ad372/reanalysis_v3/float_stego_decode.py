#!/usr/bin/env python3
import numpy as np, struct, itertools, re, math
from pathlib import Path
paths=[
 ('old0f33', Path('/home/light/Downloads/bqa-workspaces/cw-20260919-rev12-afcb24c8-f3fae673/arrays_from_validator_old_0f33d01d.npz')),
 ('new_e035', Path('/home/light/Downloads/bqa-workspaces/cw-20260919-rev12-afcb24c8-f3fae673/model_arrays_new_e035f798.npz')),
 ('d19f', Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/model_arrays_d19f_0ad372.npz')),
]
PRINT=set(range(32,127))
def score(bs): return sum(b in PRINT for b in bs)
def show(label, bs):
    # print chunks that are mostly printable and length >=8, especially 16
    outs=[]
    for n in [16,10,8]:
        for i in range(0,max(0,len(bs)-n+1)):
            chunk=bs[i:i+n]
            if score(chunk)>=n-1:
                outs.append((i,n,bytes(chunk)))
    if outs:
        print('##',label)
        for i,n,c in outs[:40]: print(i,n,repr(c.decode('latin1')))

def rows(W1,b1):
    out=[]
    for i,row in enumerate(W1):
        nz=np.where(np.abs(row)>1e-7)[0].tolist(); a,b=nz
        if abs(row[a])>=abs(row[b]): hi,lo=a,b; wh,wl=float(row[a]),float(row[b])
        else: hi,lo=b,a; wh,wl=float(row[b]),float(row[a])
        out.append((i,hi,lo,wh,wl,float(b1[i]),float(b1[i]/wh),float(b1[i]/wl)))
    return out
for name,p in paths:
    if not p.exists(): print('missing',name,p); continue
    z=np.load(p, allow_pickle=True)
    arrs=[]
    for k in z.files:
        a=z[k]
        if hasattr(a, 'dtype') and a.dtype.kind=='f': arrs.extend([float(x) for x in a.ravel()])
    print('\n====',name,'floats',len(arrs),'====')
    raw=b''.join(struct.pack('<f',x) for x in arrs)
    show('raw_float_bytes_'+name, list(raw))
    transforms={
      'round_abs_x10':[round(abs(x)*10)%256 for x in arrs],
      'round_abs_x100':[round(abs(x)*100)%256 for x in arrs],
      'round_abs_x1000':[round(abs(x)*1000)%256 for x in arrs],
      'round_abs_x10000':[round(abs(x)*10000)%256 for x in arrs],
      'floor_abs_x256':[math.floor(abs(x)*256)%256 for x in arrs],
      'mantissa_low':[struct.unpack('<I',struct.pack('<f',x))[0]&255 for x in arrs],
      'mantissa_mid':[(struct.unpack('<I',struct.pack('<f',x))[0]>>8)&255 for x in arrs],
      'mantissa_hi':[(struct.unpack('<I',struct.pack('<f',x))[0]>>16)&255 for x in arrs],
      'exp_sign':[(struct.unpack('<I',struct.pack('<f',x))[0]>>24)&255 for x in arrs],
    }
    for lab,bs in transforms.items(): show(name+'_'+lab, bs)
    W1=next(z[k] for k in z.files if z[k].shape==(8,16)); b1=next(z[k] for k in z.files if z[k].shape==(8,))
    rs=rows(W1,b1)
    print('row ratios')
    for r in rs: print(r)
    # Try packed values C+S*b/wh for likely S,C to strings
    cands=[]
    for C in [0,16,32,48,64,80,95,100,110,120,127,128]:
      for S in [64,94,95,100,127,127.5,128,255,256,512,1000,1024]:
        for sign in [1,-1]:
          chars=['?']*16; bad=0
          vals=[]
          for i,hi,lo,wh,wl,b,rh,rl in rs:
            v=C+sign*S*rh
            H=math.floor(v); L=round((v-H)*256)
            if 32<=H<=126 and 32<=L<=126:
                chars[hi]=chr(H); chars[lo]=chr(L); vals.append((H,L))
            else: bad+=1
          if bad==0:
            s=''.join(chars); cands.append((C,S,sign,s,vals))
    if cands:
        print('packed C+S*b/wh candidates')
        for C,S,sign,s,vals in cands[:50]: print(C,S,sign,repr(s),vals)
