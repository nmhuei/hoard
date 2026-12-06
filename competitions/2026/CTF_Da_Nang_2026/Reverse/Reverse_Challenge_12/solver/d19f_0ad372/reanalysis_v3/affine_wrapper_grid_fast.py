#!/usr/bin/env python3
import numpy as np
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
cs=np.arange(32,127,dtype=float)
CH,CL=np.meshgrid(cs,cs,indexing='ij')
CH=CH.ravel(); CL=CL.ravel()
CHi=CH.astype(int); CLi=CL.astype(int)
Ks=sorted(set(list(range(0,257,16))+[32,48,64,80,95,100,110,120,127,128,160,192,224,255]))
Ss=[1,2,4,8,16,32,48,63.5,64,94,95,100,127.5,128,255,256,512]

def eval_diff(s,perm,K,S,sgn):
    vals=np.array([ord(c) for c in s],dtype=float)[np.array(perm)]
    x=(vals-K)/S if sgn==1 else (K-vals)/S
    h=np.maximum(x.reshape(1,16)@W1.T+b1,0).ravel(); o=(h@W2.T+b2).ravel()
    return float(o[1]-o[0])

def best_candidate(perm,K,S,sgn,accept):
    s=['?']*16; diff=float(b2[1]-b2[0]); o0=float(b2[0]); o1=float(b2[1]); act=0
    for i,hi,lo,wh,wl,bb in rows:
        ui,uj=perm[hi],perm[lo]
        XH=(CH-K)/S if sgn==1 else (K-CH)/S
        XL=(CL-K)/S if sgn==1 else (K-CL)/S
        H=np.maximum(wh*XH+wl*XL+bb,0.0)
        DD=(W2[1,i]-W2[0,i])*H
        score=DD if accept==1 else -DD
        # tie bonus: alnum plus close to P
        bonus=(( ((CHi>=48)&(CHi<=57)) | ((CHi>=65)&(CHi<=90)) | ((CHi>=97)&(CHi<=122)) ).astype(float) +
               ( ((CLi>=48)&(CLi<=57)) | ((CLi>=65)&(CLi<=90)) | ((CLi>=97)&(CLi<=122)) ).astype(float))*1e-6
        idx=int(np.argmax(score+bonus))
        ch,cl=int(CHi[idx]),int(CLi[idx]); h=float(H[idx]); dd=float(DD[idx])
        oo0=float(W2[0,i]*h); oo1=float(W2[1,i]*h)
        s[ui]=chr(ch); s[uj]=chr(cl); diff+=dd; o0+=oo0; o1+=oo1; act+=h>1e-7
    return ''.join(s),diff,o0,o1,act

surv=[]
for pname,perm in perms.items():
  for K in Ks:
    for S in Ss:
      for sgn in [1,-1]:
        f=[eval_diff(s,perm,K,S,sgn) for s in false_probes.values()]
        # accept class1: false probes must not have diff>0
        if all(d<=0 for d in f):
            s,d,o0,o1,act=best_candidate(perm,K,S,sgn,1)
            if d>0 and s not in false_probes.values(): surv.append((abs(d),pname,K,S,sgn,1,s,d,o0,o1,act))
        # accept class0: false probes must not have diff<0
        if all(d>=0 for d in f):
            s,d,o0,o1,act=best_candidate(perm,K,S,sgn,0)
            if d<0 and s not in false_probes.values(): surv.append((abs(d),pname,K,S,sgn,0,s,d,o0,o1,act))
surv.sort(reverse=True)
seen=set(); uniq=[]
for x in surv:
    if x[6] in seen: continue
    seen.add(x[6]); uniq.append(x)
lines=['margin,perm,K,S,sign,accept_class,diff,active,out0,out1,string']
for margin,p,K,S,sgn,acc,s,d,o0,o1,act in uniq[:200]:
    lines.append(f'{margin:.6f},{p},{K},{S},{sgn},{acc},{d:.6f},{act},{o0:.6f},{o1:.6f},{s!r}')
(Path(ROOT/'reanalysis_v3'/'affine_wrapper_survivors_fast.csv')).write_text('\n'.join(lines)+'\n')
print('survivors_unique',len(uniq))
print('\n'.join(lines[:100]))
