import numpy as np
from pathlib import Path
D=np.load('model_arrays_d19f_0ad372.npz', allow_pickle=True)
W1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,16))
b1=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(8,))
W2=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(2,8))
b2=next(D[k].astype(float) for k in D.files if getattr(D[k],'shape',None)==(2,))
base_candidates=[
('row_hilo','7c5038ea9f6b42d1'),
('row_lohi','c70583aef9b6241d'),
('rev_hilo','d1426b9fea38507c'),
('rev_lohi','1d24b6f9ae8305c7'),
('invflat','3fd4c2a0587b1e69'),
('bycol0','3842506b7c9fd1ea'),
('bycol1','50d14238ea6b7c9f'),
('bycol2','50d142386b7c9fea'),
('bycol3','4250386b7cd1ea9f'),
('bycol4','ea509f427c38d16b'),
('bycol5','6b7c5042ea9f38d1'),
]
# add case/reverse only; avoid xor/add noise
cands=[]; seen=set()
for name,s in base_candidates:
    for tag,v in [('raw',s),('upper',s.upper()),('reverse',s[::-1])]:
        if len(v)==16 and v not in seen:
            seen.add(v); cands.append((name+'/'+tag,v))

def apply(s,mode):
    arr=np.array([ord(c) for c in s],float)
    if mode=='raw': x=arr
    elif mode=='div255': x=arr/255
    elif mode=='div127': x=arr/127
    elif mode=='printable01': x=(arr-32)/94
    elif mode=='center255': x=arr/127.5-1
    elif mode=='neg_center255': x=1-arr/127.5
    elif mode=='minus95': x=arr-95
    elif mode=='neg_minus95': x=95-arr
    elif mode=='minus80': x=arr-80
    elif mode=='neg_minus80': x=80-arr
    elif mode=='minus64': x=arr-64
    elif mode=='neg_minus64': x=64-arr
    else: raise ValueError(mode)
    h=np.maximum(x@W1.T+b1,0); o=h@W2.T+b2
    return h,o
modes=['raw','div255','div127','printable01','center255','neg_center255','minus95','neg_minus95','minus80','neg_minus80','minus64','neg_minus64']
lines=['name,string,best_mode,diff,out0,out1,active,min_hidden,max_hidden,notes']
for name,s in cands:
    best=None
    notes=[]
    for m in modes:
        h,o=apply(s,m); diff=float(o[1]-o[0])
        # score both possibilities: accept class 1 big diff, accept class 0 big -diff, and hidden-zero closeness
        metrics=[('class1',diff),('class0',-diff),('zero_hidden',-float(np.linalg.norm(h)))]
        for kind,score in metrics:
            rec=(score,kind,m,diff,float(o[0]),float(o[1]),int((h>1e-7).sum()),float(h.min()),float(h.max()))
            if best is None or rec>best: best=rec
    score,kind,m,diff,o0,o1,act,hmin,hmax=best
    if kind!='zero_hidden': notes.append(kind)
    if all(c in '0123456789abcdefABCDEF' for c in s): notes.append('hex16')
    if name.startswith('row_hilo'): notes.append('struct-main')
    lines.append(f'{name},{s},{m},{diff:.6f},{o0:.6f},{o1:.6f},{act},{hmin:.6f},{hmax:.6f},{"|".join(notes)}')
Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/structural_candidates_offline_scores.csv').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:40]))
