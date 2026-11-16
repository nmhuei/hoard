#!/usr/bin/env python3
import numpy as np, itertools
from pathlib import Path
ROOT=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372')
D=np.load(ROOT/'model_arrays_d19f_0ad372.npz')
W1=next(D[k] for k in D.files if D[k].shape==(8,16)); b1=next(D[k] for k in D.files if D[k].shape==(8,))
W2=next(D[k] for k in D.files if D[k].shape==(2,8)); b2=next(D[k] for k in D.files if D[k].shape==(2,))
rows=[]
for i,row in enumerate(W1):
    nz=np.where(np.abs(row)>1e-7)[0].tolist(); a,b=nz
    if abs(row[a])>=abs(row[b]): hi,lo=a,b
    else: hi,lo=b,a
    rows.append((i,hi,lo,float(row[hi]),float(row[lo]),float(b1[i])))
pair_hilo=[]; pair_lohi=[]
for _,hi,lo,_,_,_ in rows:
    pair_hilo += [hi,lo]; pair_lohi += [lo,hi]
perms={'id':list(range(16)),'rev':list(reversed(range(16))),'pair_hilo':pair_hilo,'pair_lohi':pair_lohi}
for name,perm in list(perms.items()):
    inv=[0]*16
    for si,mp in enumerate(perm): inv[mp]=si
    perms['inv_'+name]=inv
false_probes={'A16':'A'*16,'space16':' '*16,'tilde16':'~'*16,'zero16':'0'*16,'cand1':'RJaxxxxx9xAOOxx+','cand2':'CG<00000O0LEE00W','cand3':'ealxxxxxYx\\ccxxQ','flagU':'FLAG{3ba30d527d}','flagl':'flag{3ba30d527d}'}
chars=range(32,127)
Ks=list(range(0,257,4))+[32,48,64,80,95,100,110,120,127,128,160,192,224,255]
Ss=[0.25,0.5,1,2,4,8,16,32,48,63.5,64,94,95,100,127,127.5,128,255,256,512,1024]

def eval_s(s,perm,K,S,sgn):
    vals=np.array([ord(c) for c in s],dtype=float)[np.array(perm)]
    x=(vals-K)/S if sgn==1 else (K-vals)/S
    h=np.maximum(x.reshape(1,16)@W1.T+b1,0).ravel(); o=(h@W2.T+b2).ravel()
    return float(o[1]-o[0]),float(o[0]),float(o[1]),int(np.count_nonzero(h>1e-7))

def best_candidate(perm,K,S,sgn,accept):
    # accept class1 -> maximize diff; accept class0 -> minimize diff
    s=['?']*16; diff=float(b2[1]-b2[0]); o0=float(b2[0]); o1=float(b2[1]); act=0
    for i,hi,lo,wh,wl,bb in rows:
        ui,uj=perm[hi],perm[lo]
        best=None
        for ch in chars:
            for cl in chars:
                xh=(ch-K)/S if sgn==1 else (K-ch)/S
                xl=(cl-K)/S if sgn==1 else (K-cl)/S
                h=max(wh*xh+wl*xl+bb,0.0)
                dd=float((W2[1,i]-W2[0,i])*h)
                oo0=float(W2[0,i]*h); oo1=float(W2[1,i]*h)
                score=dd if accept==1 else -dd
                score2=(score, int(chr(ch).isalnum())+int(chr(cl).isalnum()), -abs(ch-80)-abs(cl-80))
                if best is None or score2>best[0]: best=(score2,ch,cl,h,dd,oo0,oo1)
        _,ch,cl,h,dd,oo0,oo1=best
        s[ui]=chr(ch); s[uj]=chr(cl); diff+=dd; o0+=oo0; o1+=oo1; act+=h>1e-7
    return ''.join(s),diff,o0,o1,act

survivors=[]
for pname,perm in perms.items():
  for K in sorted(set(Ks)):
    for S in Ss:
      for sgn in [1,-1]:
        # compute false probe diffs
        f={name:eval_s(s,perm,K,S,sgn)[0] for name,s in false_probes.items()}
        for accept in [1,0]:
            # class1 accept means diff>0; class0 means diff<0
            bad=[n for n,d in f.items() if (d>0 if accept==1 else d<0)]
            if bad: continue
            s,d,o0,o1,act=best_candidate(perm,K,S,sgn,accept)
            is_accept=(d>0 if accept==1 else d<0)
            if is_accept and s not in false_probes.values():
                margin=abs(d)
                survivors.append((margin,pname,K,S,sgn,accept,s,d,o0,o1,act))
survivors.sort(reverse=True)
lines=['margin,perm,K,S,sign,accept_class,diff,active,out0,out1,string']
for margin,p,K,S,sgn,accept,s,d,o0,o1,act in survivors[:300]:
    lines.append(f'{margin:.6f},{p},{K},{S},{sgn},{accept},{d:.6f},{act},{o0:.6f},{o1:.6f},{s!r}')
(Path(ROOT/'reanalysis_v3'/'affine_wrapper_survivors.csv')).write_text('\n'.join(lines)+'\n')
print('survivors',len(survivors))
print('\n'.join(lines[:80]))
